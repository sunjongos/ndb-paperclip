// @ts-nocheck
(function () {
  // VS Code API
  const vscode = acquireVsCodeApi();

  // DOM Elements
  const chatContainer = document.getElementById('chat-container');
  const userInput = document.getElementById('user-input');
  const sendBtn = document.getElementById('send-btn');
  const clearBtn = document.getElementById('clear-btn');
  const modelSelect = document.getElementById('model-select');
  const statusText = document.getElementById('status-text');

  let isGenerating = false;
  let currentAssistantBubble = null;
  let currentResponseText = '';

  // ---- Auto-resize textarea ----
  userInput.addEventListener('input', () => {
    userInput.style.height = 'auto';
    userInput.style.height = Math.min(userInput.scrollHeight, 120) + 'px';
  });

  // ---- Send message ----
  function sendMessage() {
    const text = userInput.value.trim();
    if (!text || isGenerating) return;

    // Remove welcome message
    const welcome = chatContainer.querySelector('.welcome-message');
    if (welcome) welcome.remove();

    // Add user message
    appendMessage('user', text);

    // Clear input
    userInput.value = '';
    userInput.style.height = 'auto';

    // Send to extension
    vscode.postMessage({ type: 'sendMessage', text: text });
  }

  sendBtn.addEventListener('click', sendMessage);

  userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  });

  // ---- Clear chat ----
  clearBtn.addEventListener('click', () => {
    chatContainer.innerHTML = `
      <div class="welcome-message">
        <div class="welcome-icon">✨</div>
        <h3>Antigravity Ollama</h3>
        <p>로컬 AI 어시스턴트에게 무엇이든 물어보세요.<br>인터넷 연결 없이 동작합니다.</p>
      </div>
    `;
    setStatus('준비됨', '');
  });

  // ---- Model select ----
  modelSelect.addEventListener('change', () => {
    vscode.postMessage({ type: 'switchModel', model: modelSelect.value });
  });

  // Request model list on load
  vscode.postMessage({ type: 'getModels' });

  // ---- Append message to chat ----
  function appendMessage(role, text) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;

    const labelDiv = document.createElement('div');
    labelDiv.className = 'message-label';

    if (role === 'user') {
      labelDiv.innerHTML = '<span class="label-icon">👤</span> You';
    } else if (role === 'assistant') {
      labelDiv.innerHTML = '<span class="label-icon">🤖</span> Ollama';
    } else if (role === 'error') {
      labelDiv.innerHTML = '<span class="label-icon">⚠️</span> Error';
    }

    const bubbleDiv = document.createElement('div');
    bubbleDiv.className = 'message-bubble';
    bubbleDiv.textContent = text;

    messageDiv.appendChild(labelDiv);
    messageDiv.appendChild(bubbleDiv);
    chatContainer.appendChild(messageDiv);
    scrollToBottom();

    return bubbleDiv;
  }

  // ---- Typing indicator ----
  function showTypingIndicator() {
    const indicator = document.createElement('div');
    indicator.id = 'typing-indicator';
    indicator.className = 'message assistant';
    indicator.innerHTML = `
      <div class="message-label">
        <span class="label-icon">🤖</span> Ollama
      </div>
      <div class="typing-indicator">
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
      </div>
    `;
    chatContainer.appendChild(indicator);
    scrollToBottom();
  }

  function removeTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) indicator.remove();
  }

  // ---- Status ----
  function setStatus(text, className) {
    statusText.textContent = text;
    statusText.className = className || '';
  }

  // ---- Scroll ----
  function scrollToBottom() {
    chatContainer.scrollTop = chatContainer.scrollHeight;
  }

  // ---- Format text (basic markdown) ----
  function formatResponse(text) {
    // Simple code block detection
    let formatted = text
      .replace(/```(\w*)\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>')
      .replace(/`([^`]+)`/g, '<code>$1</code>')
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>');
    return formatted;
  }

  // ---- Handle messages from extension ----
  window.addEventListener('message', (event) => {
    const message = event.data;

    switch (message.type) {
      case 'startResponse':
        isGenerating = true;
        currentResponseText = '';
        sendBtn.disabled = true;
        setStatus('생성 중...', 'generating');
        showTypingIndicator();
        break;

      case 'streamToken':
        if (!currentAssistantBubble) {
          removeTypingIndicator();
          currentAssistantBubble = appendMessage('assistant', '');
        }
        currentResponseText += message.token;
        currentAssistantBubble.innerHTML = formatResponse(currentResponseText);
        scrollToBottom();
        break;

      case 'endResponse':
        isGenerating = false;
        currentAssistantBubble = null;
        currentResponseText = '';
        sendBtn.disabled = false;
        removeTypingIndicator();
        setStatus('준비됨', '');
        break;

      case 'error':
        isGenerating = false;
        currentAssistantBubble = null;
        currentResponseText = '';
        sendBtn.disabled = false;
        removeTypingIndicator();
        appendMessage('error', message.message);
        setStatus('오류 발생', 'error');
        break;

      case 'clearChat':
        chatContainer.innerHTML = `
          <div class="welcome-message">
            <div class="welcome-icon">✨</div>
            <h3>Antigravity Ollama</h3>
            <p>로컬 AI 어시스턴트에게 무엇이든 물어보세요.<br>인터넷 연결 없이 동작합니다.</p>
          </div>
        `;
        setStatus('준비됨', '');
        break;

      case 'modelsList':
        modelSelect.innerHTML = '';
        (message.models || []).forEach((m) => {
          const opt = document.createElement('option');
          opt.value = m;
          opt.textContent = m;
          modelSelect.appendChild(opt);
        });
        break;

      case 'modelChanged':
        setStatus(`모델: ${message.model}`, '');
        setTimeout(() => setStatus('준비됨', ''), 2000);
        break;
    }
  });
})();
