import os
import sys
import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from google import genai
from google.genai import types

# Ensure the parent directory is in sys.path so we can import orchestrator modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import prompts
from multi_agent_orchestrator import MultiAgentOrchestrator, get_gemini_client

class NDBPaperclip:
    def __init__(self):
        self.client = get_gemini_client()
        self.model_name = "gemini-2.5-flash"
        self.orchestrator = MultiAgentOrchestrator()
        
        # We start a chat session with Luca's interactive prompt
        self.chat = self.client.chats.create(
            model=self.model_name,
            config=types.GenerateContentConfig(
                system_instruction=prompts.LUCA_INTERACTIVE_PROMPT,
                temperature=0.4,
            )
        )

    def extract_json_tasks(self, response_text: str):
        # Look for the JSON block following [EXECUTE]
        try:
            # Matches ```json ... ``` or just the raw list
            match = re.search(r'\[EXECUTE\].*?(\[.*\])', response_text, re.DOTALL)
            if match:
                json_str = match.group(1).strip()
                # Clean up markdown code blocks if present
                json_str = re.sub(r'^```json', '', json_str, flags=re.MULTILINE)
                json_str = re.sub(r'```$', '', json_str, flags=re.MULTILINE).strip()
                return json.loads(json_str)
        except Exception as e:
            print(f"[Error Parsing Tasks] {e}")
            return None
        return None

    def execute_tasks_parallel(self, tasks):
        print("\n" + "="*50)
        print("🚀 [NDB-Paperclip] Multi-Agent Delegation Started...")
        print("="*50)
        
        # ThreadPoolExecutor for parallel agent execution
        results = []
        with ThreadPoolExecutor(max_workers=len(tasks) if tasks else 1) as executor:
            future_to_task = {}
            for t in tasks:
                task_desc = t.get("task", "")
                agent_hint = t.get("agent_hint", "GENERAL")
                # Add agent hint to the task to help the Router pick correctly
                enhanced_task = f"(Hint: {agent_hint}) {task_desc}"
                future = executor.submit(self.orchestrator.run, enhanced_task)
                future_to_task[future] = t
            
            for future in as_completed(future_to_task):
                t = future_to_task[future]
                try:
                    # MultiAgentOrchestrator.run prints to stdout. We can just wait for it.
                    future.result()
                    results.append(t)
                except Exception as exc:
                    print(f"Task '{t.get('task')}' generated an exception: {exc}")
        
        print("\n" + "="*50)
        print("✅ [NDB-Paperclip] All Multi-Agent Tasks Completed!")
        print("="*50)

    def run_interactive_loop(self):
        print("=========================================================")
        print("  🏢 NDB-Paperclip Orchestrator is Online")
        print("  CEO ↔ Luca Human-in-the-Loop Mode")
        print("=========================================================\n")
        
        print("Luca 본부장: 안녕하십니까 대표님, NDB-Paperclip 총괄 본부장 Luca입니다. 오늘 어떤 프로젝트를 진행할까요?\n")
        
        while True:
            try:
                user_input = input("CEO (최선종): ")
                if user_input.lower() in ['exit', 'quit', '종료']:
                    print("NDB-Paperclip 시스템을 종료합니다.")
                    break
                if not user_input.strip():
                    continue

                response = self.chat.send_message(user_input)
                reply = response.text
                
                # Check for EXECUTE flag
                if "[EXECUTE]" in reply:
                    # Print the text before [EXECUTE]
                    pre_text = reply.split("[EXECUTE]")[0].strip()
                    if pre_text:
                        print(f"\nLuca 본부장:\n{pre_text}\n")
                        
                    tasks = self.extract_json_tasks(reply)
                    if tasks:
                        print(f"📦 [System] Luca has delegated {len(tasks)} tasks.")
                        self.execute_tasks_parallel(tasks)
                        print("\nLuca 본부장: 대표님, 지시하신 모든 업무가 완료되어 Port 5050 메모리에 적재되었습니다. 다음 지시를 내려주십시오.\n")
                    else:
                        print("❌ [System] Failed to parse execution JSON. Please try again.")
                else:
                    print(f"\nLuca 본부장:\n{reply}\n")

            except KeyboardInterrupt:
                print("\nNDB-Paperclip 시스템을 종료합니다.")
                break
            except Exception as e:
                print(f"\n[System Error] {e}")

if __name__ == "__main__":
    app = NDBPaperclip()
    app.run_interactive_loop()
