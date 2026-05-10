import urllib.request
import json
import traceback

class AgentMemory:
    """
    Unified SDK for AI Agents to interface with the Port 5050 Persistent Memory Server.
    """
    MEMORY_SERVER_URL = "http://localhost:5050"

    @classmethod
    def ingest(cls, agent_name: str, text: str, tags=None) -> bool:
        """
        Stores a memory into the shared Persistent Memory server.
        """
        if tags is None:
            tags = []
        
        tag_string = " ".join([f"#{t}" for t in set(tags + [agent_name])])
        full_text = f"{text} {tag_string}".strip()

        try:
            data = json.dumps({'text': full_text}).encode('utf-8')
            req = urllib.request.Request(
                f'{cls.MEMORY_SERVER_URL}/ingest', 
                data=data, 
                headers={'Content-Type': 'application/json'}
            )
            response = urllib.request.urlopen(req, timeout=10)
            return response.status == 200
        except Exception as e:
            print(f"[{agent_name}] ❌ Memory Ingest Error: {str(e)}")
            return False

    @classmethod
    def query(cls, agent_name: str, question: str) -> str:
        """
        Queries the shared Persistent Memory server.
        """
        try:
            data = json.dumps({'question': question}).encode('utf-8')
            req = urllib.request.Request(
                f'{cls.MEMORY_SERVER_URL}/query', 
                data=data, 
                headers={'Content-Type': 'application/json'}
            )
            response = urllib.request.urlopen(req, timeout=30)
            result = json.loads(response.read().decode('utf-8', errors='ignore'))
            return result.get('result', '')
        except Exception as e:
            print(f"[{agent_name}] ❌ Memory Query Error: {str(e)}")
            return ""

    @classmethod
    def ingest_error(cls, agent_name: str, context: str, exception: Exception):
        """
        Self-Healing Protocol: Automatically formats and ingests stack traces.
        """
        import sys
        
        # Use traceback.format_exception safely
        exc_type, exc_value, exc_traceback = sys.exc_info()
        if exc_type is None:
            error_details = str(exception)
        else:
            error_details = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
            
        memory_text = f"CRITICAL ERROR in [{context}]:\n{error_details}"
        cls.ingest(agent_name, memory_text, tags=["Error", "SelfHealingRequired", "Bug"])
        print(f"[{agent_name}] 🚑 Error automatically reported to Port 5050 Memory for Self-Healing.")
