import os
import time
import requests
from google import genai
from google.genai import types
import prompts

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
            "GENERAL": prompts.GENERAL_PROMPT
        }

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
        user_prompt = f"Task: {task}"
        response = self._call_llm(prompts.ROUTER_PROMPT, user_prompt).strip()
        
        # Clean up response just in case the LLM is chatty
        for agent in self.agent_prompts.keys():
            if agent in response.upper():
                print(f"[Router] Selected Agent: {agent}")
                return agent
                
        print("[Router] Defaulting to GENERAL agent.")
        return "GENERAL"

    def execute_with_self_verification(self, agent_name: str, task: str) -> str:
        agent_sys_prompt = self.agent_prompts[agent_name]
        
        current_solution = ""
        feedback = ""
        
        for iteration in range(1, self.max_iterations + 1):
            print(f"\n[{agent_name}] --- Iteration {iteration} Execution ---")
            
            if iteration == 1:
                user_prompt = f"Execute the following task:\n{task}"
            else:
                user_prompt = f"The previous solution was rejected by QA. Fix the following issues:\n{feedback}\n\nOriginal Task: {task}\n\nPrevious Solution: {current_solution}"
                
            current_solution = self._call_llm(agent_sys_prompt, user_prompt)
            print(f"[{agent_name}] Generated solution (Preview): {current_solution[:100]}...")
            
            print(f"\n[SuperReviewer] Checking the solution against requirements...")
            reviewer_prompt = f"Original Task: {task}\n\nAgent's Solution: {current_solution}"
            review_result = self._call_llm(prompts.REVIEWER_PROMPT, reviewer_prompt).strip()
            
            if review_result.startswith("PASS"):
                print("[SuperReviewer] PASS! The solution meets all requirements.")
                return current_solution
            elif review_result.startswith("REJECT"):
                feedback = review_result[len("REJECT"):].strip()
                print(f"[SuperReviewer] REJECTED. Feedback: {feedback[:150]}...")
            else:
                feedback = review_result
                print(f"[SuperReviewer] (Ambiguous Result) TREATED AS REJECTED. Feedback: {feedback[:150]}...")
                
        print("\n[Orchestrator] Max iterations reached. Returning the latest solution, though it may not be perfect.")
        return current_solution

    def save_to_memory(self, agent_name: str, task: str, final_solution: str):
        print("\n[Memory Layer] Saving insight to shared memory (Port 5050)...")
        content_to_save = f"Task: {task}\nSuccessfully executed by: {agent_name}\n\nFinal Approved Solution:\n{final_solution}"
        
        try:
            resp = requests.post(
                "http://localhost:5050/ingest", 
                json={"text": content_to_save, "agent_id": f"Orchestrator->{agent_name}"},
                timeout=5
            )
            if resp.status_code == 200:
                print("[Memory Layer] Successfully saved!")
            else:
                print(f"[Memory Layer] Warning: Server returned status {resp.status_code}")
        except Exception as e:
            print(f"[Memory Layer] Error saving to memory: {e}")

    def run(self, task: str):
        print(f"=== Multi-Agent Orchestrator Started ===")
        print(f"Task: {task}\n")
        
        # 1. Routing
        agent_name = self.route_task(task)
        
        # 2. Execution & Verification Loop
        final_solution = self.execute_with_self_verification(agent_name, task)
        
        # 3. Memory Saving
        self.save_to_memory(agent_name, task, final_solution)
        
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
