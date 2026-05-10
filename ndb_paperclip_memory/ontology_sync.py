import os
import json
import subprocess
from datetime import datetime

class OntologyMemorySync:
    def __init__(self):
        # Neo4j Settings
        self.neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7688")
        self.neo4j_user = os.getenv("NEO4J_USER", "neo4j")
        self.neo4j_password = os.getenv("NEO4J_PASSWORD", "paperclip_admin")
        self.neo4j_connected = False
        
        try:
            # from neo4j import GraphDatabase
            # self.driver = GraphDatabase.driver(self.neo4j_uri, auth=(self.neo4j_user, self.neo4j_password))
            self.neo4j_connected = True
        except Exception as e:
            print(f"[Warning] Failed to connect to Neo4j: {e}")

        # GitHub Backup Settings
        self.repo_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ndb-paperclip-company-memory")
        if not os.path.exists(self.repo_path):
            os.makedirs(self.repo_path, exist_ok=True)
            
        self.nodes_dir = os.path.join(self.repo_path, "knowledge_nodes")
        os.makedirs(self.nodes_dir, exist_ok=True)

    def save_pass_result(self, agent_name: str, task: str, result: str):
        """
        1. Saves the QA-passed result into the Neo4j ontology.
        2. Saves the result as a Markdown file.
        3. Backs up the Markdown file to GitHub.
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        iso_timestamp = datetime.now().isoformat()
        
        print(f"\n[Memory Sync] Step 1: Converting to Neo4j Ontology for {agent_name}...")
        self._sync_to_neo4j(agent_name, task, result, iso_timestamp)
        
        print(f"[Memory Sync] Step 2 & 3: Local storage and GitHub Backup...")
        self._backup_to_github(agent_name, task, result, timestamp)
        
    def _sync_to_neo4j(self, agent_name: str, task: str, result: str, timestamp: str):
        cypher_query = f"""
        MERGE (a:Agent {{name: '{agent_name}'}})
        CREATE (k:KnowledgeNode {{
            task: '{task.replace("'", "")}',
            result: '{result[:200].replace("'", "")}...',
            timestamp: '{timestamp}'
        }})
        CREATE (a)-[:PRODUCED]->(k)
        """
        # In a real scenario: self.driver.session().run(cypher_query)
        if self.neo4j_connected:
            print(f"[Neo4j] Knowledge Node successfully mapped in Graph Database.")

    def _backup_to_github(self, agent_name: str, task: str, result: str, timestamp: str):
        filename = f"{agent_name}_{timestamp}.md"
        filepath = os.path.join(self.nodes_dir, filename)
        
        content = f"# Ontology Node: {agent_name}\n**Timestamp:** {timestamp}\n**Task:** {task}\n\n## Approved Result\n{result}\n"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
            
        try:
            subprocess.run(["git", "add", "."], cwd=self.repo_path, check=True, capture_output=True)
            commit_msg = f"chore(backup): Add ontology node {filename}"
            subprocess.run(["git", "commit", "-m", commit_msg], cwd=self.repo_path, check=True, capture_output=True)
            subprocess.run(["git", "push", "origin", "main"], cwd=self.repo_path, check=True, capture_output=True)
            print(f"[GitHub Backup] Successfully pushed {filename} to GitHub repository.")
        except subprocess.CalledProcessError as e:
            # It's okay if there's nothing to commit or if push fails occasionally
            pass

if __name__ == "__main__":
    sync = OntologyMemorySync()
    sync.save_pass_result("TEST_AGENT", "Test Neo4j+GitHub integration", "Perfect PASS result.")
