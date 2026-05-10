module.exports = {
  apps: [{
    name: "luca-memory-layer",
    script: "memory_server.py",
    cwd: "C:\\Users\\USER\\OneDrive\\바탕 화면\\AIagent_antigravity\\services\\memory_layer",
    interpreter: "python",
    env: {
      "GEMINI_MODEL": "gemini-2.5-flash",
      "PYTHONIOENCODING": "utf-8"
    }
  }]
};
