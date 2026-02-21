import sys
import subprocess
import json
import os
import time

# Configuration
WORKSPACE_DIR = "/Users/yamaguchinaoyuki/Desktop/PROJECT_main"
MCP_SCRIPT = os.path.join(WORKSPACE_DIR, "nexus_memory_mcp.py")
TEST_FILE = os.path.join(WORKSPACE_DIR, "ナレッジ・ベース (Knowledge)/アイディアメモ/1.md")

def send_rpc_request(proc, method, params=None, req_id=1):
    req = {
        "jsonrpc": "2.0",
        "id": req_id,
        "method": method,
        "params": params or {}
    }
    input_str = json.dumps(req) + "\n"
    proc.stdin.write(input_str)
    proc.stdin.flush()

def read_rpc_response(proc, req_id):
    start_time = time.time()
    while time.time() - start_time < 30: # 30s timeout for thinking
        line = proc.stdout.readline()
        if not line:
            return None
        
        try:
            resp = json.loads(line)
            # print(f"[DEBUG] RX: {line.strip()}", file=sys.stderr)
            if resp.get("id") == req_id:
                return resp
            # Ignore other logs or notifications
        except json.JSONDecodeError:
            continue
    return None

def main():
    print(f"Starting verification with {MCP_SCRIPT}...", file=sys.stderr)
    
    # 1. Start MCP Server
    proc = subprocess.Popen(
        [sys.executable, MCP_SCRIPT],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=sys.stderr, # Pass stderr through
        text=True,
        bufsize=0
    )
    
    try:
        # 2. Initialize
        print("[INFO] Initializing...", file=sys.stderr)
        send_rpc_request(proc, "initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "verifier", "version": "1.0"}
        }, req_id=1)
        resp = read_rpc_response(proc, 1)
        if not resp or "error" in resp:
            print(f"[FAIL] Init failed: {resp}", file=sys.stderr)
            return

        # 3. List Agents
        print("[INFO] Checking for existing agents...", file=sys.stderr)
        send_rpc_request(proc, "tools/call", {
            "name": "list_agents",
            "arguments": {}
        }, req_id=3)
        resp = read_rpc_response(proc, 3)
        
        agent_id = None
        
        if resp and "result" in resp and not resp["result"].get("isError"):
            agents_str = resp["result"]["content"][0]["text"]
            if "No agents found" not in agents_str and "ID:" in agents_str:
                for line in agents_str.splitlines():
                    if "ID:" in line:
                        agent_id = line.split("ID:")[1].strip().strip(")")
                        print(f"[INFO] Found existing agent: {agent_id}", file=sys.stderr)
                        break
        
        # 4. Force creating a NEW local agent for clean verification
        print(f"[INFO] Forcing creation of 'LocalVerificationAgent'...", file=sys.stderr)
        agent_id = None # Ignore existing ones
        
        # 4. Create Agent if needed
        if not agent_id:
            print("[INFO] No agents found. Checking models...", file=sys.stderr)
            
            # 4a. List Models
            send_rpc_request(proc, "tools/call", {
                "name": "list_models",
                "arguments": {}
            }, req_id=9)
            resp = read_rpc_response(proc, 9)
            
            selected_model = None
            if resp and "result" in resp and not resp["result"].get("isError"):
                models_str = resp["result"]["content"][0]["text"]
                print(f"[INFO] Available Models:\n{models_str}", file=sys.stderr)
                
                # 5. Create Local Agent if needed
        if not agent_id:
            print(f"[INFO] Creating 'LocalVerificationAgent' using local model...", file=sys.stderr)
            
            send_rpc_request(proc, "tools/call", {
                "name": "create_local_agent",
                "arguments": {
                    "name": "LocalVerificationAgent",
                    "system_prompt": "You are a helpful assistant intended for system verification using local models."
                }
            }, req_id=10)
            
            resp = read_rpc_response(proc, 10)
            if resp and "result" in resp:
                result_text = resp["result"].get("content", [{}])[0].get("text", "")
                print(f"[INFO] Creation Result: {result_text}", file=sys.stderr)
                if "ID: " in result_text:
                    agent_id = result_text.split("ID: ")[1].split(")")[0]
                    print(f"[SUCCESS] Created Agent ID: {agent_id}", file=sys.stderr)
            else:
                print(f"[FAIL] Failed to create local agent: {resp}", file=sys.stderr)

        # 6. Send Message
        if agent_id:
            # Use a file from knowledge base
            knowledge_file = "/Users/yamaguchinaoyuki/Desktop/PROJECT_main/ナレッジ・ベース (Knowledge)/アイディアメモ/次世代AI開発OSの構想.md"
            content = ""
            if os.path.exists(knowledge_file):
                with open(knowledge_file, "r") as f:
                    content = f.read()
            else:
                content = "This is a test message for local model verification."

            print(f"[INFO] Sending message to {agent_id} ({len(content)} chars)...", file=sys.stderr)
            
            send_rpc_request(proc, "tools/call", {
                "name": "send_message",
                "arguments": {
                    "agent_id": agent_id,
                    "message": f"以下のメモ内容について考え、重要な知見として記憶してください。\n\n{content}"
                }
            }, req_id=20)
            
            resp = read_rpc_response(proc, 20)
            if resp and "result" in resp:
                print(f"[SUCCESS] Message sent and response received!", file=sys.stderr)
                print(f"Response Summary: {resp['result'].get('content', [{}])[0].get('text', '')[:500]}...", file=sys.stderr)
            else:
                print(f"[FAIL] Failed to get response: {resp}", file=sys.stderr)

        # ── クリーンアップ ──────────────────────────────────────────
        # Stdio process will kill itself once we close stdin or it finishes
        proc.stdin.close()
        proc.terminate()
        print("\nVerification process finished.", file=sys.stderr)

    except Exception as e:
        print(f"[ERROR] {e}", file=sys.stderr)
    finally:
        # Ensure process is terminated even if an exception occurs before explicit cleanup
        if proc.poll() is None: # Check if process is still running
            proc.kill()

if __name__ == "__main__":
    main()
