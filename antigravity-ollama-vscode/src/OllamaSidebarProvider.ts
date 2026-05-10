import * as vscode from 'vscode';
import * as http from 'http';
import * as https from 'https';

export class OllamaSidebarProvider implements vscode.WebviewViewProvider {
  private _view?: vscode.WebviewView;
  private _abortController?: AbortController;

  constructor(
    private readonly _extensionUri: vscode.Uri,
    private readonly _context: vscode.ExtensionContext
  ) {}

  public resolveWebviewView(
    webviewView: vscode.WebviewView,
    _context: vscode.WebviewViewResolveContext,
    _token: vscode.CancellationToken
  ) {
    this._view = webviewView;

    webviewView.webview.options = {
      enableScripts: true,
      localResourceRoots: [
        vscode.Uri.joinPath(this._extensionUri, 'media')
      ]
    };

    webviewView.webview.html = this._getHtmlForWebview(webviewView.webview);

    // Handle messages from the webview
    webviewView.webview.onDidReceiveMessage(async (message) => {
      switch (message.type) {
        case 'sendMessage':
          await this._handleChatMessage(message.text);
          break;
        case 'stopGeneration':
          this._abortController?.abort();
          break;
        case 'getModels':
          const models = await this.fetchModels();
          this._view?.webview.postMessage({ type: 'modelsList', models });
          break;
        case 'switchModel':
          const config = vscode.workspace.getConfiguration('antigravity-ollama');
          await config.update('model', message.model, vscode.ConfigurationTarget.Global);
          this._view?.webview.postMessage({ type: 'modelChanged', model: message.model });
          break;
      }
    });
  }

  public clearChat() {
    this._view?.webview.postMessage({ type: 'clearChat' });
  }

  public async fetchModels(): Promise<string[]> {
    const config = vscode.workspace.getConfiguration('antigravity-ollama');
    const endpoint = config.get<string>('endpoint', 'http://localhost:11434');

    return new Promise((resolve) => {
      const url = new URL(`${endpoint}/api/tags`);
      const requester = url.protocol === 'https:' ? https : http;

      const req = requester.get(url.toString(), (res) => {
        let data = '';
        res.on('data', (chunk: Buffer) => { data += chunk.toString(); });
        res.on('end', () => {
          try {
            const json = JSON.parse(data);
            const models = (json.models || []).map((m: any) => m.name || m.model);
            resolve(models);
          } catch {
            resolve([]);
          }
        });
      });
      req.on('error', () => resolve([]));
      req.end();
    });
  }

  private async _handleChatMessage(userMessage: string) {
    const config = vscode.workspace.getConfiguration('antigravity-ollama');
    const model = config.get<string>('model', 'gemma4:e4b');
    const endpoint = config.get<string>('endpoint', 'http://localhost:11434');

    // Send "typing" indicator
    this._view?.webview.postMessage({ type: 'startResponse' });

    try {
      const url = new URL(`${endpoint}/api/generate`);
      const postData = JSON.stringify({
        model: model,
        prompt: userMessage,
        stream: true
      });

      const requester = url.protocol === 'https:' ? https : http;

      const req = requester.request(url.toString(), {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Content-Length': Buffer.byteLength(postData)
        }
      }, (res) => {
        let buffer = '';

        res.on('data', (chunk: Buffer) => {
          buffer += chunk.toString();
          // Process NDJSON lines
          const lines = buffer.split('\n');
          buffer = lines.pop() || '';

          for (const line of lines) {
            if (line.trim()) {
              try {
                const json = JSON.parse(line);
                if (json.response) {
                  this._view?.webview.postMessage({
                    type: 'streamToken',
                    token: json.response
                  });
                }
                if (json.done) {
                  this._view?.webview.postMessage({ type: 'endResponse' });
                }
              } catch {
                // skip malformed JSON
              }
            }
          }
        });

        res.on('end', () => {
          // Process remaining buffer
          if (buffer.trim()) {
            try {
              const json = JSON.parse(buffer);
              if (json.response) {
                this._view?.webview.postMessage({
                  type: 'streamToken',
                  token: json.response
                });
              }
            } catch { /* ignore */ }
          }
          this._view?.webview.postMessage({ type: 'endResponse' });
        });

        res.on('error', (err: Error) => {
          this._view?.webview.postMessage({
            type: 'error',
            message: `응답 수신 오류: ${err.message}`
          });
        });
      });

      req.on('error', (err: Error) => {
        this._view?.webview.postMessage({
          type: 'error',
          message: `Ollama 연결 실패: ${err.message}\n\nOllama가 실행 중인지 확인해주세요.`
        });
      });

      req.write(postData);
      req.end();

    } catch (err: any) {
      this._view?.webview.postMessage({
        type: 'error',
        message: `오류 발생: ${err.message}`
      });
    }
  }

  private _getHtmlForWebview(webview: vscode.Webview): string {
    const styleUri = webview.asWebviewUri(
      vscode.Uri.joinPath(this._extensionUri, 'media', 'main.css')
    );
    const scriptUri = webview.asWebviewUri(
      vscode.Uri.joinPath(this._extensionUri, 'media', 'main.js')
    );
    const nonce = getNonce();

    return /*html*/ `<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${webview.cspSource} 'unsafe-inline'; script-src 'nonce-${nonce}';">
  <link href="${styleUri}" rel="stylesheet">
  <title>Antigravity Ollama</title>
</head>
<body>
  <div id="app">
    <!-- Header -->
    <div class="header">
      <div class="header-title">
        <span class="header-icon">🤖</span>
        <span>Antigravity Ollama</span>
      </div>
      <div class="header-controls">
        <select id="model-select" title="모델 선택">
          <option value="gemma4:e4b">gemma4:e4b</option>
        </select>
        <button id="clear-btn" title="대화 초기화">🗑️</button>
      </div>
    </div>

    <!-- Chat Area -->
    <div id="chat-container">
      <div class="welcome-message">
        <div class="welcome-icon">✨</div>
        <h3>Antigravity Ollama</h3>
        <p>로컬 AI 어시스턴트에게 무엇이든 물어보세요.<br>인터넷 연결 없이 동작합니다.</p>
      </div>
    </div>

    <!-- Input Area -->
    <div class="input-area">
      <div class="input-wrapper">
        <textarea id="user-input" placeholder="메시지를 입력하세요..." rows="1"></textarea>
        <button id="send-btn" title="전송">
          <span class="send-icon">▶</span>
        </button>
      </div>
      <div class="input-footer">
        <span id="status-text">준비됨</span>
      </div>
    </div>
  </div>

  <script nonce="${nonce}" src="${scriptUri}"></script>
</body>
</html>`;
  }
}

function getNonce(): string {
  let text = '';
  const possible = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  for (let i = 0; i < 32; i++) {
    text += possible.charAt(Math.floor(Math.random() * possible.length));
  }
  return text;
}
