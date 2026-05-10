from flask import Flask, request, jsonify
import asyncio
import os
import threading
import json
from pathlib import Path


def load_openclaw_gemini_key():
    candidates = [
        Path(r"C:\Users\sunjo\.openclaw\openclaw.json"),
    ]
    for path in candidates:
        try:
            if not path.exists():
                continue
            cfg = json.loads(path.read_text(encoding="utf-8-sig"))
            key = cfg.get("tools", {}).get("web", {}).get("search", {}).get("gemini", {}).get("apiKey")
            if isinstance(key, str) and key.strip():
                return key.strip()
        except Exception:
            pass
    return None


# Prefer the validated OpenClaw Gemini key for the shared memory server.
config_gemini_key = load_openclaw_gemini_key()
if config_gemini_key:
    os.environ["GEMINI_API_KEY"] = config_gemini_key
elif "GOOGLE_API_KEY" in os.environ and os.environ["GOOGLE_API_KEY"].strip():
    os.environ["GEMINI_API_KEY"] = os.environ["GOOGLE_API_KEY"]
elif "GEMINI_API_KEY" not in os.environ or not os.environ["GEMINI_API_KEY"].strip():
    # .env 파일에서 로드 (하드코딩 금지)
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    if not os.environ.get("GEMINI_API_KEY", "").strip():
        raise RuntimeError("GEMINI_API_KEY not set. Check .env file.")

from core import build_memory_agents, store_memory, read_all_memories, read_consolidation_history, read_unconsolidated_memories
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

app = Flask(__name__)

# Initialize Memory Agent Runner
class MemoryAgent:
    def __init__(self):
        self.agent = build_memory_agents()
        self.session_service = InMemorySessionService()
        self.runner = Runner(
            agent=self.agent,
            app_name="shared_memory_layer",
            session_service=self.session_service,
        )

    async def run(self, message: str, user_id: str = "collective_memory") -> str:
        session = await self.session_service.create_session(
            app_name="shared_memory_layer", user_id=user_id,
        )
        content = types.Content(role="user", parts=[types.Part.from_text(text=message)])
        response = ""
        async for event in self.runner.run_async(
            user_id=user_id, session_id=session.id, new_message=content,
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if hasattr(part, "text") and part.text:
                        response += part.text
        return response

memory_agent = MemoryAgent()

# Helper function to run async methods from Flask sync context
def run_async(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    return loop.run_until_complete(coro)


import traceback
import re


def fallback_ingest(text: str, agent_id: str = "UnknownAgent"):
    summary = text.strip().replace("\r", " ").replace("\n", " ")[:240]
    entities = []
    topics = ["shared-memory", "fallback"]
    importance = 0.8
    return store_memory(
        raw_text=text,
        summary=summary,
        entities=entities,
        topics=topics,
        importance=importance,
        source=f"fallback:{agent_id}",
    )


def fallback_query(question: str):
    memories = read_all_memories(limit=50).get("memories", [])
    consolidations = read_consolidation_history(limit=10).get("consolidations", [])
    tokens = [t.lower() for t in re.findall(r"[A-Za-z0-9가-힣_\-]+", question) if len(t) >= 2]

    def score_memory(m):
        hay = " ".join([
            str(m.get("raw_text", "")),
            str(m.get("summary", "")),
            " ".join(m.get("entities", []) or []),
            " ".join(m.get("topics", []) or []),
        ]).lower()
        return sum(1 for t in tokens if t in hay)

    ranked = sorted(memories, key=score_memory, reverse=True)
    ranked = [m for m in ranked if score_memory(m) > 0][:5]
    if not ranked:
        ranked = memories[:5]

    lines = []
    if ranked:
        lines.append("Recent relevant memories:")
        for m in ranked:
            lines.append(f"- [Memory {m.get('id')}] {m.get('summary')}")
    if consolidations:
        lines.append("")
        lines.append("Recent consolidations:")
        for c in consolidations[:3]:
            lines.append(f"- [Insight] {c.get('summary')}: {c.get('insight')}")
    if not lines:
        return "No relevant memories found."
    return "\n".join(lines)


@app.route('/ingest', methods=['POST'])
def ingest():
    data = request.json
    text = data.get('text')
    agent_id = data.get('agent_id', 'UnknownAgent')
    if not text:
        return jsonify({"error": "text is required"}), 400

    try:
        msg = f"Remember this information from {agent_id}:\n\n{text}"
        result = run_async(memory_agent.run(msg, user_id="collective_memory"))
        return jsonify({"status": "success", "mode": "adk", "result": result})
    except Exception as e:
        fallback = fallback_ingest(text, agent_id=agent_id)
        return jsonify({
            "status": "success",
            "mode": "fallback",
            "result": fallback.get("summary", "Stored."),
            "warning": str(e),
        })

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    question = data.get('question')
    agent_id = data.get('agent_id', 'UnknownAgent')
    if not question:
        return jsonify({"error": "question is required"}), 400

    try:
        msg = f"Query memory. Context: Asked by {agent_id}. Question: {question}"
        result = run_async(memory_agent.run(msg, user_id="collective_memory"))
        return jsonify({"status": "success", "mode": "adk", "result": result})
    except Exception as e:
        result = fallback_query(question)
        return jsonify({
            "status": "success",
            "mode": "fallback",
            "result": result,
            "warning": str(e),
        })

@app.route('/consolidate', methods=['POST'])
def consolidate():
    try:
        msg = "Consolidate all recent unconsolidated memories now."
        result = run_async(memory_agent.run(msg, user_id="collective_memory"))
        return jsonify({"status": "success", "mode": "adk", "result": result})
    except Exception as e:
        pending = read_unconsolidated_memories(limit=15)
        return jsonify({
            "status": "success",
            "mode": "fallback",
            "result": f"ADK consolidation unavailable; {pending.get('count', 0)} unconsolidated memories pending.",
            "warning": str(e),
        })

def background_consolidation_loop():
    """Periodically triggers consolidation in the background"""
    import time
    while True:
        try:
            time.sleep(3600) # Once an hour
            print("[Auto-Consolidation] Triggering hourly background consolidation...")
            run_async(memory_agent.run("Consolidate all recent unconsolidated memories now.", user_id="collective_memory"))
        except Exception as e:
            print(f"[Auto-Consolidation Error] {e}")

if __name__ == '__main__':
    # Start auto-consolidation background thread
    t = threading.Thread(target=background_consolidation_loop, daemon=True)
    t.start()
    
    print("🚀 Shared Persistent Memory Server running on port 5050")
    app.run(host='0.0.0.0', port=5050)
