import * as vscode from 'vscode';
import { OllamaSidebarProvider } from './OllamaSidebarProvider';

export function activate(context: vscode.ExtensionContext) {
  console.log('[Antigravity Ollama] Extension activated!');

  const provider = new OllamaSidebarProvider(context.extensionUri, context);

  context.subscriptions.push(
    vscode.window.registerWebviewViewProvider(
      'antigravity.ollamaSidebarView',
      provider,
      { webviewOptions: { retainContextWhenHidden: true } }
    )
  );

  // Command to clear chat
  context.subscriptions.push(
    vscode.commands.registerCommand('antigravity-ollama.clearChat', () => {
      provider.clearChat();
    })
  );

  // Command to switch model
  context.subscriptions.push(
    vscode.commands.registerCommand('antigravity-ollama.switchModel', async () => {
      const models = await provider.fetchModels();
      if (models.length === 0) {
        vscode.window.showErrorMessage('Ollama가 실행 중이 아니거나 모델이 없습니다.');
        return;
      }
      const selected = await vscode.window.showQuickPick(models, {
        placeHolder: '사용할 모델을 선택하세요'
      });
      if (selected) {
        const config = vscode.workspace.getConfiguration('antigravity-ollama');
        await config.update('model', selected, vscode.ConfigurationTarget.Global);
        vscode.window.showInformationMessage(`모델이 ${selected}(으)로 변경되었습니다.`);
      }
    })
  );
}

export function deactivate() {
  console.log('[Antigravity Ollama] Extension deactivated.');
}
