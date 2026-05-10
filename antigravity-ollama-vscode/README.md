# Antigravity Ollama - VS Code Extension

로컬 Ollama LLM과 대화할 수 있는 VS Code 사이드바 익스텐션입니다.

## Features

- 🤖 VS Code 사이드바에서 로컬 AI와 채팅
- ⚡ 스트리밍 응답 (토큰 단위 실시간 출력)
- 🔄 모델 전환 (gemma4:e4b, gemma4:ndb 등)
- 🌙 VS Code 테마와 자동 연동되는 프리미엄 다크 UI
- 🔒 인터넷 연결 불필요, 완전한 오프라인 동작

## 사용법

### 1. 개발 모드로 실행
1. 이 폴더를 VS Code에서 엽니다
2. `F5` 키를 눌러 Extension Development Host를 실행합니다
3. 좌측 Activity Bar에 나타나는 🤖 아이콘을 클릭합니다
4. 채팅 입력창에 질문을 입력하고 Enter를 누릅니다

### 2. VSIX로 설치 (영구 설치)
```bash
npm install -g @vscode/vsce
vsce package
code --install-extension antigravity-ollama-1.0.0.vsix
```

## 요구 사항

- [Ollama](https://ollama.com)가 로컬에서 실행 중이어야 합니다 (기본: `localhost:11434`)
- 최소 하나의 모델이 설치되어 있어야 합니다 (예: `ollama pull gemma4:e4b`)

## 설정

| 설정 | 기본값 | 설명 |
|------|--------|------|
| `antigravity-ollama.model` | `gemma4:e4b` | 사용할 Ollama 모델 이름 |
| `antigravity-ollama.endpoint` | `http://localhost:11434` | Ollama API 엔드포인트 |
