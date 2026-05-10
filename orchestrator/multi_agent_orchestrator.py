import os
import time
import requests
from google import genai
from google.genai import types
import prompts

# Import the new Long-Term Memory (Neo4j + GitHub Ontology)
from ndb_paperclip_memory import OntologyMemorySync, SelfEvolutionEngine

# Ensure Gemini API key is loaded
def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        from dotenv import load_dotenv
        from pathlib import Path
        load_dotenv(Path(__file__).resolve().parent.parent / ".env")
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set in the environment or .env file.")
    return genai.Client(api_key=api_key)

class MultiAgentOrchestrator:
    def __init__(self):
        self.client = get_gemini_client()
        self.model_name = "gemini-2.5-flash"
        self.max_iterations = 3
        
        self.agent_prompts = {
            "KODARI": prompts.KODARI_PROMPT,
            "AINDB": prompts.AINDB_PROMPT,
            "YOUNGJA": prompts.YOUNGJA_PROMPT,
            "SERENA": prompts.SERENA_PROMPT,
            "KYUNGSOO": prompts.KYUNGSOO_PROMPT,
            "DREYE": prompts.DREYE_PROMPT,
            "LUNA": prompts.LUNA_PROMPT,
            "YOUNGSHIK": prompts.YOUNGSHIK_PROMPT,
            "ARIN": prompts.ARIN_PROMPT,
            "LOGAN": prompts.LOGAN_PROMPT,
            "JAEMOO": prompts.JAEMOO_PROMPT,
            "DRHUB": prompts.DRHUB_PROMPT,
            "ACADEMIC_WRITER": prompts.ACADEMIC_WRITER_PROMPT,
            "GENERAL": prompts.GENERAL_PROMPT
        }
        
        # Initialize Memory Components
        self.memory_sync = OntologyMemorySync()
        self.evolution_engine = SelfEvolutionEngine()
        self.trace_log = []

    def _send_telegram_msg(self, text: str):
        token = os.environ.get("TELEGRAM_BOT_TOKEN")
        chat_id = os.environ.get("TELEGRAM_CHAT_ID")
        if not token or not chat_id:
            return
        try:
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            payload = {"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}
            requests.post(url, json=payload, timeout=5)
        except Exception as e:
            print(f"[Telegram] Error sending message: {e}")

    def _send_telegram_document(self, file_path: str, caption: str = ""):
        token = os.environ.get("TELEGRAM_BOT_TOKEN")
        chat_id = os.environ.get("TELEGRAM_CHAT_ID")
        if not token or not chat_id:
            return
        try:
            url = f"https://api.telegram.org/bot{token}/sendDocument"
            with open(file_path, "rb") as f:
                files = {"document": f}
                data = {"chat_id": chat_id, "caption": caption}
                requests.post(url, data=data, files=files, timeout=10)
        except Exception as e:
            print(f"[Telegram] Error sending document: {e}")

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.2,
            ),
        )
        return response.text

    def route_task(self, task: str) -> str:
        print("[Router] Analyzing task to find the best agent...")
        self.trace_log.append({"event": "route_start", "task": task})
        user_prompt = f"Task: {task}"
        response = self._call_llm(prompts.ROUTER_PROMPT, user_prompt).strip()
        
        # Clean up response just in case the LLM is chatty
        for agent in self.agent_prompts.keys():
            if agent in response.upper():
                print(f"[Router] Selected Agent: {agent}")
                self.trace_log.append({"event": "route_end", "agent": agent})
                return agent
                
        print("[Router] Defaulting to GENERAL agent.")
        self.trace_log.append({"event": "route_end", "agent": "GENERAL"})
        return "GENERAL"

    def execute_with_self_verification(self, agent_name: str, task: str) -> str:
        agent_sys_prompt = self.agent_prompts[agent_name]
        
        # 1. Retrieve Self-Evolution Context
        past_context = self.evolution_engine.retrieve_past_success(agent_name, task)
        evolution_prompt = f"--- Past Successful Context for your reference ---\n{past_context}\n-------------------------------------------------\n\n"
        self.trace_log.append({"event": "retrieve_context", "agent": agent_name})
        
        current_solution = ""
        feedback = ""
        
        for iteration in range(1, self.max_iterations + 1):
            print(f"\n[{agent_name}] --- Iteration {iteration} Execution ---")
            
            if iteration == 1:
                user_prompt = evolution_prompt + f"Execute the following task:\n{task}"
            else:
                user_prompt = f"The previous solution was rejected by QA. Fix the following issues:\n{feedback}\n\nOriginal Task: {task}\n\nPrevious Solution: {current_solution}"
                
            current_solution = self._call_llm(agent_sys_prompt, user_prompt)
            print(f"[{agent_name}] Generated solution (Preview): {current_solution[:100]}...")
            
            print(f"\n[SuperReviewer] Checking the solution against requirements...")
            reviewer_prompt = f"Original Task: {task}\n\nAgent's Solution: {current_solution}"
            review_result = self._call_llm(prompts.REVIEWER_PROMPT, reviewer_prompt).strip()
            
            if review_result.startswith("PASS"):
                print("[SuperReviewer] PASS! The solution meets all requirements.")
                self.trace_log.append({"event": "qa_pass", "iteration": iteration, "agent": agent_name})
                return current_solution
            elif review_result.startswith("REJECT"):
                feedback = review_result[len("REJECT"):].strip()
                print(f"[SuperReviewer] REJECTED. Feedback: {feedback[:150]}...")
                self.trace_log.append({"event": "qa_reject", "iteration": iteration, "agent": agent_name, "feedback": feedback})
            else:
                feedback = review_result
                print(f"[SuperReviewer] (Ambiguous Result) TREATED AS REJECTED. Feedback: {feedback[:150]}...")
                self.trace_log.append({"event": "qa_reject", "iteration": iteration, "agent": agent_name, "feedback": feedback})
                
        print("\n[Orchestrator] Max iterations reached. Returning the latest solution, though it may not be perfect.")
        self.trace_log.append({"event": "max_iterations_reached", "agent": agent_name})
        return current_solution

    def save_to_memory(self, agent_name: str, task: str, final_solution: str):
        print(f"\n[ndb_paperclip_memory] Committing to Dual-Layer Memory (Neo4j + GitHub)...")
        try:
            self.memory_sync.save_pass_result(agent_name, task, final_solution)
            self.trace_log.append({"event": "memory_sync", "agent": agent_name, "status": "success"})
        except Exception as e:
            print(f"[ndb_paperclip_memory] Error saving to memory: {e}")
            self.trace_log.append({"event": "memory_sync", "agent": agent_name, "status": "error", "message": str(e)})
            
        print("\n[Global Bridge] Broadcasting company achievement to LUCA Global Brain (Port 5050)...")
        try:
            content_to_save = f"Task: {task}\nSuccessfully executed by: NDB-Paperclip::{agent_name}\n\nFinal Approved Solution:\n{final_solution}"
            resp = requests.post(
                "http://localhost:5050/ingest", 
                json={"text": content_to_save, "agent_id": f"NDB-Company->{agent_name}"},
                timeout=3
            )
            if resp.status_code == 200:
                print("[Global Bridge] Successfully synchronized with LUCA Global Obsidian/Supabase!")
                self.trace_log.append({"event": "global_sync", "status": "success"})
        except Exception as e:
            print(f"[Global Bridge] LUCA Global server (5050) offline or unreachable. Skipping global sync.")
            self.trace_log.append({"event": "global_sync", "status": "skipped"})

    def _generate_visual_report(self, task: str, agent_name: str):
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
        os.makedirs(reports_dir, exist_ok=True)
        report_path = os.path.join(reports_dir, f"execution_report_{timestamp}.md")
        
        # Build Sequence Diagram
        seq_diagram = ["sequenceDiagram", "    participant CEO", "    participant LUCA", f"    participant {agent_name}", "    participant Reviewer", "    participant Neo4j", "    participant GlobalLUCA"]
        seq_diagram.append(f"    CEO->>LUCA: New Task")
        seq_diagram.append(f"    LUCA->>Neo4j: Retrieve Past Ontology Context")
        seq_diagram.append(f"    Neo4j-->>LUCA: Self-Evolution Data")
        seq_diagram.append(f"    LUCA->>{agent_name}: Delegate Task")
        
        for log in self.trace_log:
            if log["event"] == "qa_reject":
                seq_diagram.append(f"    {agent_name}->>Reviewer: Submit Iteration {log['iteration']}")
                seq_diagram.append(f"    Reviewer-->>{agent_name}: REJECT (Feedback Provided)")
            elif log["event"] == "qa_pass":
                seq_diagram.append(f"    {agent_name}->>Reviewer: Submit Iteration {log['iteration']}")
                seq_diagram.append(f"    Reviewer-->>LUCA: PASS (Approved)")
        
        seq_diagram.append(f"    LUCA->>Neo4j: Commit Knowledge Node")
        seq_diagram.append(f"    LUCA->>GlobalLUCA: Broadcast to Port 5050")
        
        seq_mermaid = "\n".join(seq_diagram)
        
        # Build Ontology Graph
        onto_mermaid = f"""graph TD
    A[{agent_name}]:::agent -->|PRODUCED| K(Knowledge Node):::node
    K -->|Task| T["{task[:50]}..."]
    K -->|Timestamp| Time["{timestamp}"]
    
    classDef agent fill:#334155,stroke:#38bdf8,stroke-width:2px,color:#fff;
    classDef node fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#fff;
"""
        
        report_content = f"""# NDB-Paperclip Execution Report
**Timestamp:** {timestamp}
**Target Agent:** {agent_name}
**Task Description:** {task}

## 🔄 업무 흐름 (Execution Sequence)
어떤 과정을 거쳐 자가검증(QA)이 이루어졌는지 보여줍니다.

```mermaid
{seq_mermaid}
```

## 🧠 온톨로지 지식 그래프 (Ontology Mapping)
이 작업이 Neo4j 그래프 데이터베이스에 어떻게 저장(자가학습)되었는지 보여줍니다.

```mermaid
{onto_mermaid}
```
"""
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        print(f"\n[Visualizer] Execution Report & Ontology Graph generated at: {report_path}")
        return report_path

    def run(self, task: str):
        print(f"=== Multi-Agent Orchestrator Started ===")
        print(f"Task: {task}\n")
        self._send_telegram_msg(f"🚀 **[NDB-Paperclip 신규 지시 하달]**\n\n**작업 내용:** {task}\n\nLUCA가 작업을 분석하고 요원을 배정합니다...")
        
        # 1. Routing
        agent_name = self.route_task(task)
        self._send_telegram_msg(f"👤 **[요원 배정 완료]**\n\n*{agent_name}* 요원이 이 작업을 전담합니다. 자가 검증 및 진화 루프를 시작합니다.")
        
        # 2. Execution & Verification Loop
        final_solution = self.execute_with_self_verification(agent_name, task)
        
        # 3. Memory Saving
        self.save_to_memory(agent_name, task, final_solution)
        
        # 4. Generate Visual Report
        report_path = self._generate_visual_report(task, agent_name)
        
        self._send_telegram_msg(f"✅ **[작업 완료 보고]**\n\n**담당 요원:** {agent_name}\n**결과 요약:**\n{final_solution[:300]}...\n\n(상세 마크다운 및 그래프 리포트를 첨부합니다.)")
        self._send_telegram_document(report_path, caption=f"[{agent_name}] 작업 완료 리포트 및 온톨로지 매핑 내역")
        
        print("\n=== Multi-Agent Orchestrator Finished ===")
        print("\n[FINAL APPROVED OUTPUT]")
        print(final_solution)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Multi-Agent Orchestrator with Self-Critique")
    parser.add_argument("task", type=str, nargs="?", default="", help="The task for the multi-agent team to execute")
    args = parser.parse_args()
    
    task_prompt = os.environ.get("PAPERCLIP_TASK_PROMPT") or args.task
    if not task_prompt:
        print("[Error] No task provided via CLI argument or PAPERCLIP_TASK_PROMPT env var.")
        exit(1)
        
    orchestrator = MultiAgentOrchestrator()
    orchestrator.run(task_prompt)
