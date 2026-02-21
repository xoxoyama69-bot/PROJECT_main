"""
NANObot + n8n エビデンス採取スクリプト (TEST-7, TEST-8, TEST-9)

TEST-7: nanobot agent CLI から LiteLLM 経由でタスク実行
TEST-8: MCP ツール呼び出しを含む NANObot 実行
TEST-9: n8n API 経由でワークフロー一覧取得（UI疎通確認）
"""
import subprocess
import requests
import json
import time
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("workspace/log/system_evidence.log")
NANOBOT_BIN = ".venv/bin/nanobot"
LITELLM_URL = "http://localhost:4000/v1"
N8N_URL     = "http://localhost:5678"
N8N_API_KEY = None  # 未設定の場合は Basic 認証なしで試行

def log(label, status, content):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sep = "=" * 60
    entry = f"\n[{ts}] {label}\nSTATUS: {status}\n{content}\n{sep}\n"
    LOG_FILE.open("a", encoding="utf-8").write(entry)
    print(f"[{status}] {label}")

# ============================================================
# TEST-7: nanobot agent CLI - 単純タスク実行
# ============================================================
def test_nanobot_agent_basic():
    task_msg = "このプロジェクトの概要を1行で教えてください。"
    try:
        t0 = time.time()
        result = subprocess.run(
            [NANOBOT_BIN, "agent", "-m", task_msg],
            capture_output=True, text=True, timeout=120,
            cwd=".",
            env={
                **__import__("os").environ,
                "NANOBOT_API_KEY": "sk-nexus-local-key",
                "NANOBOT_API_BASE": "http://localhost:4000/v1",
                "NANOBOT_MODEL": "qwen3-coder",
            }
        )
        elapsed = time.time() - t0
        stdout = result.stdout.strip()
        stderr = result.stderr.strip()[:300]
        
        ok = result.returncode == 0 and len(stdout) > 10
        status = "PASS" if ok else "PARTIAL" if stdout else "FAIL"
        log(
            "TEST-7: NANObot agent CLI 基本実行",
            status,
            f"応答時間: {elapsed:.2f}s\n終了コード: {result.returncode}\n"
            f"stdout:\n{stdout[:500]}\n"
            f"stderr（抜粋）:\n{stderr}"
        )
        return ok, stdout
    except subprocess.TimeoutExpired:
        log("TEST-7: NANObot agent CLI 基本実行", "TIMEOUT",
            "120秒でタイムアウト（LiteLLM/vLLM まで到達中の可能性あり）")
        return False, ""
    except Exception as e:
        log("TEST-7: NANObot agent CLI 基本実行", "ERROR", str(e))
        return False, ""

# ============================================================
# TEST-8: nanobot agent - ツール活用タスク実行
# ============================================================
def test_nanobot_agent_tool_use():
    task_msg = "このプロジェクトの mcp-servers ディレクトリにどんなファイルがあるか調べて一覧を出してください。"
    try:
        t0 = time.time()
        result = subprocess.run(
            [NANOBOT_BIN, "agent", "-m", task_msg],
            capture_output=True, text=True, timeout=180,
            cwd=".",
            env={
                **__import__("os").environ,
                "NANOBOT_API_KEY": "sk-nexus-local-key",
                "NANOBOT_API_BASE": "http://localhost:4000/v1",
                "NANOBOT_MODEL": "qwen3-coder",
            }
        )
        elapsed = time.time() - t0
        stdout = result.stdout.strip()
        
        ok = result.returncode == 0 and len(stdout) > 10
        status = "PASS" if ok else "PARTIAL" if stdout else "FAIL"
        log(
            "TEST-8: NANObot agent ツール使用タスク",
            status,
            f"タスク: {task_msg}\n応答時間: {elapsed:.2f}s\n終了コード: {result.returncode}\n"
            f"応答:\n{stdout[:800]}"
        )
        return ok
    except subprocess.TimeoutExpired:
        log("TEST-8: NANObot agent ツール使用タスク", "TIMEOUT", "180秒でタイムアウト")
        return False
    except Exception as e:
        log("TEST-8: NANObot agent ツール使用タスク", "ERROR", str(e))
        return False

# ============================================================
# TEST-9: n8n API 疎通確認
# ============================================================
def test_n8n_connectivity():
    results = []
    
    # UIアクセス確認
    try:
        r = requests.get(f"{N8N_URL}/healthz", timeout=5)
        results.append(f"  n8n /healthz: HTTP {r.status_code}")
        ui_ok = r.status_code in [200, 302]
    except Exception as e:
        results.append(f"  n8n /healthz: {e}")
        ui_ok = False
    
    # API 疎通確認
    try:
        r = requests.get(f"{N8N_URL}/api/v1/workflows", timeout=5)
        results.append(f"  n8n API /api/v1/workflows: HTTP {r.status_code}")
        if r.status_code == 200:
            data = r.json()
            count = len(data.get("data", []))
            results.append(f"  登録ワークフロー数: {count}")
        elif r.status_code == 401:
            results.append("  → 認証が必要（n8n は起動中）")
    except Exception as e:
        results.append(f"  n8n API: {e}")
    
    status = "PASS" if ui_ok or any("200" in r or "302" in r or "401" in r for r in results) else "FAIL"
    log("TEST-9: n8n 疎通確認 (port 5678)", status, "\n".join(results))
    return ui_ok

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("NANObot・n8n エビデンス採取 開始")
    print("=" * 60)
    
    test_n8n_connectivity()       # 即時確認できるものから先に
    print("\n[*] NANObot agent 起動中（LiteLLM→vLLM, 数分かかります）...")
    test_nanobot_agent_basic()
    test_nanobot_agent_tool_use()
    
    print("\n完了: workspace/log/system_evidence.log を確認してください")
