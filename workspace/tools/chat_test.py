#!/usr/bin/env python3
import httpx
import json

# vllm-mlx の現状の仕様に合わせ、UDSではなくTCP(8000)経由でテストする
def chat_test_pro(port=8000):
    url = f"http://localhost:{port}/v1/chat/completions"
    print(f"--- High-End Logic Test (TCP: {url}) ---")
    
    client = httpx.Client()

    while True:
        prompt = input("Prompt > ").strip()
        if prompt.lower() in ['q', 'exit']: break
        
        payload = {
            "model": "qwen3-coder-local",
            "messages": [{"role": "user", "content": prompt}],
            "stream": True,
            "tools": [
                {"type": "function", "function": {"name": "test_exec", "parameters": {"type": "object", "properties": {"cmd": {"type": "string"}}}}}
            ]
        }

        # 実行
        with client.stream("POST", url, json=payload, timeout=None) as r:
            for line in r.iter_lines():
                if not line.startswith("data: "): continue
                content = line[6:]
                if content == "[DONE]": break
                
                try:
                    data = json.loads(content)
                    delta = data["choices"][0]["delta"]
                    
                    if "content" in delta and delta["content"]:
                        print(delta["content"], end="", flush=True)
                    if delta.get("tool_calls"):
                        print(f"\n[TOOL_CALL detected: {json.dumps(delta['tool_calls'])}]", end="")
                except Exception:
                    continue
        print("\n")

if __name__ == "__main__":
    chat_test_pro()