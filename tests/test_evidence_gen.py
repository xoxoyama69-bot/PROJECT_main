"""
全エビデンス採取スクリプト
担当: vLLM 直接 + LiteLLM 経由 の全項目を対話ログとして記録する
"""
import requests
import json
import time
from datetime import datetime
from pathlib import Path

VLLM_URL = "http://localhost:8000/v1"
LITELLM_URL = "http://localhost:4000/v1"
LOG_FILE = Path("workspace/log/system_evidence.log")
PROJECT_FILE = "mcp-servers/nexus_knowledge_mcp.py"

def log(label, status, content):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sep = "=" * 60
    entry = f"\n[{ts}] {label}\nSTATUS: {status}\n{content}\n{sep}\n"
    LOG_FILE.open("a", encoding="utf-8").write(entry)
    print(f"[{status}] {label}")

def chat(base_url, model, messages, tools=None, max_tokens=512, timeout=300):
    """統一チャット関数"""
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
    }
    if tools:
        payload["tools"] = tools
    try:
        t0 = time.time()
        r = requests.post(f"{base_url}/chat/completions", json=payload, timeout=timeout)
        elapsed = time.time() - t0
        if r.status_code == 200:
            data = r.json()
            msg = data["choices"][0]["message"]
            return True, elapsed, msg
        else:
            return False, 0, {"error": f"HTTP {r.status_code}: {r.text[:200]}"}
    except Exception as e:
        return False, 0, {"error": str(e)}

# ============================================================
# TEST 1: vLLM - 日本語会話
# ============================================================
def test_vllm_japanese():
    ok, t, msg = chat(
        VLLM_URL, "vllm-mlx",
        [{"role": "user", "content": "あなたは何を得意としていますか？日本語の技術的な説明が得意ですか？"}],
        max_tokens=300
    )
    content = msg.get("content", msg.get("error", ""))
    status = "PASS" if ok else "FAIL"
    log("TEST-1: vLLM 日本語会話", status,
        f"応答時間: {t:.2f}s\n応答内容:\n{content}")
    return ok

# ============================================================
# TEST 2: vLLM - コード生成
# ============================================================
def test_vllm_code_gen():
    ok, t, msg = chat(
        VLLM_URL, "vllm-mlx",
        [{"role": "user", "content": "Pythonでフィボナッチ数列を生成する関数を書いてください。型ヒントとdocstringを含めてください。"}],
        max_tokens=400
    )
    content = msg.get("content", msg.get("error", ""))
    status = "PASS" if ok and "def " in content else "FAIL"
    log("TEST-2: vLLM コード生成", status,
        f"応答時間: {t:.2f}s\n生成コード:\n{content}")
    return ok

# ============================================================
# TEST 3: vLLM - ファイル内コード認識
# ============================================================
def test_vllm_file_recognition():
    try:
        code = Path(PROJECT_FILE).read_text(encoding="utf-8")[:2000]
    except Exception as e:
        log("TEST-3: vLLM ファイル内コード認識", "ERROR", f"ファイル読み込み失敗: {e}")
        return False
    ok, t, msg = chat(
        VLLM_URL, "vllm-mlx",
        [{"role": "user", "content": f"以下のコードの主要クラスとその責務を日本語で説明してください:\n\n```python\n{code}\n```"}],
        max_tokens=500
    )
    content = msg.get("content", msg.get("error", ""))
    status = "PASS" if ok else "FAIL"
    log("TEST-3: vLLM ファイル内コード認識", status,
        f"対象ファイル: {PROJECT_FILE}\n応答時間: {t:.2f}s\n解析結果:\n{content}")
    return ok

# ============================================================
# TEST 4: vLLM - ツール使用 (tool_call)
# ============================================================
def test_vllm_tool_use():
    tools = [{
        "type": "function",
        "function": {
            "name": "search_knowledge",
            "description": "ナレッジベースを検索して関連情報を取得します",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "検索クエリ"}
                },
                "required": ["query"]
            }
        }
    }]
    ok, t, msg = chat(
        VLLM_URL, "vllm-mlx",
        [{"role": "user", "content": "このプロジェクトのMCPサーバーについて調べてください"}],
        tools=tools, max_tokens=300
    )
    has_tool_call = bool(msg.get("tool_calls"))
    status = "PASS" if ok and has_tool_call else "PARTIAL" if ok else "FAIL"
    tool_detail = json.dumps(msg.get("tool_calls"), ensure_ascii=False) if has_tool_call else "(ツール呼び出しなし)"
    log("TEST-4: vLLM ツール使用", status,
        f"応答時間: {t:.2f}s\nツール呼び出し: {tool_detail}\nテキスト応答: {msg.get('content', '')[:200]}")
    return ok

# ============================================================
# TEST 5: LiteLLM 経由 (NANObot が使う経路)
# ============================================================
def test_litellm_path():
    ok, t, msg = chat(
        LITELLM_URL, "qwen3-coder",
        [{"role": "user", "content": "LiteLLM経由でのテストです。応答してください。"}],
        max_tokens=100
    )
    content = msg.get("content", msg.get("error", ""))
    status = "PASS" if ok else "FAIL"
    log("TEST-5: LiteLLM 経由 (NANObot 経路)", status,
        f"エンドポイント: {LITELLM_URL}\nモデル: qwen3-coder\n応答時間: {t:.2f}s\n応答:\n{content}")
    return ok

# ============================================================
# TEST 6: MCP Knowledge サーバー疎通確認
# ============================================================
def test_mcp_connectivity():
    results = []
    for name, port, path in [("Knowledge MCP", 8765, "/mcp"), ("Memory MCP", 8766, "/mcp")]:
        try:
            r = requests.get(f"http://localhost:{port}/", timeout=5)
            results.append(f"  {name} (:{port}): HTTP {r.status_code} - UP")
        except Exception as e:
            results.append(f"  {name} (:{port}): {e}")
    status = "PASS" if all("UP" in r for r in results) or any("404" in r or "406" in r for r in results) else "FAIL"
    log("TEST-6: MCP サーバー疎通", status, "\n".join(results))

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    LOG_FILE.write_text("# NEXUS SYSTEM FULL EVIDENCE LOG\n", encoding="utf-8")
    print("=" * 60)
    print("NEXUS システム 全エビデンス採取開始")
    print("=" * 60)

    test_vllm_japanese()
    test_vllm_code_gen()
    test_vllm_file_recognition()
    test_vllm_tool_use()
    test_litellm_path()
    test_mcp_connectivity()

    print("\n完了: workspace/log/system_evidence.log を確認してください")
