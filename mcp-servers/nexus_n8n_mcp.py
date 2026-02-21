#!/usr/bin/env python3
"""
nexus_n8n_mcp.py - NEXUS n8n MCP Server
n8n REST API を Python から叩く MCP ツール群
依存: fastmcp, httpx
"""

import os
import json
import httpx
from fastmcp import FastMCP

N8N_BASE_URL = os.getenv("N8N_BASE_URL", "http://localhost:5678/api/v1")
N8N_API_KEY  = os.getenv("N8N_API_KEY", "")

mcp = FastMCP("nexus_n8n")

def _headers() -> dict:
    return {"X-N8N-API-KEY": N8N_API_KEY, "Content-Type": "application/json"}

# -------------------------------------------------------
@mcp.tool()
def n8n_list_workflows() -> str:
    """n8n の全ワークフロー一覧を取得する（ID・名前・active 状態を返す）"""
    r = httpx.get(f"{N8N_BASE_URL}/workflows?limit=50", headers=_headers(), timeout=10)
    r.raise_for_status()
    data = r.json().get("data", [])
    rows = [f"ID={w['id']} | name={w['name']} | active={w['active']}" for w in data]
    return "\n".join(rows) if rows else "ワークフローが見つかりません"

@mcp.tool()
def n8n_activate_workflow(workflow_id: str) -> str:
    """指定したワークフローを有効化する。workflow_id は n8n のワークフロー ID"""
    r = httpx.patch(
        f"{N8N_BASE_URL}/workflows/{workflow_id}",
        headers=_headers(),
        json={"active": True},
        timeout=15
    )
    r.raise_for_status()
    d = r.json()
    return f"✅ 有効化完了: {d.get('name', workflow_id)} (active={d.get('active')})"

@mcp.tool()
def n8n_deactivate_workflow(workflow_id: str) -> str:
    """指定したワークフローを無効化する。workflow_id は n8n のワークフロー ID"""
    r = httpx.patch(
        f"{N8N_BASE_URL}/workflows/{workflow_id}",
        headers=_headers(),
        json={"active": False},
        timeout=15
    )
    r.raise_for_status()
    d = r.json()
    return f"⏸ 無効化完了: {d.get('name', workflow_id)} (active={d.get('active')})"

@mcp.tool()
def n8n_get_executions(workflow_id: str = "", limit: int = 10) -> str:
    """ワークフローの実行履歴を取得する。workflow_id を指定しない場合は全ワークフローの履歴"""
    params = f"limit={limit}" + (f"&workflowId={workflow_id}" if workflow_id else "")
    r = httpx.get(f"{N8N_BASE_URL}/executions?{params}", headers=_headers(), timeout=10)
    r.raise_for_status()
    data = r.json().get("data", [])
    if not data:
        return "実行履歴がありません"
    rows = []
    for ex in data:
        rows.append(f"execId={ex['id']} | wf={ex.get('workflowId','')} | status={ex.get('status','')} | startedAt={ex.get('startedAt','')[:19]}")
    return "\n".join(rows)

@mcp.tool()
def n8n_trigger_workflow(workflow_id: str, payload: str = "{}") -> str:
    """
    指定したワークフローを手動実行する。
    workflow_id: ワークフロー ID
    payload: JSON 文字列で渡すデータ（例: '{\"key\": \"value\"}'）
    """
    try:
        data = json.loads(payload)
    except Exception:
        data = {}
    r = httpx.post(
        f"{N8N_BASE_URL}/workflows/{workflow_id}/run",
        headers=_headers(),
        json=data,
        timeout=30
    )
    r.raise_for_status()
    result = r.json()
    return f"🚀 実行開始: executionId={result.get('executionId', 'N/A')}"

@mcp.tool()
def n8n_create_workflow_from_json(workflow_json: str) -> str:
    """
    JSON 文字列からワークフローを n8n に作成（インポート）する。
    workflow_json: n8n ワークフロー JSON の文字列
    """
    try:
        wf = json.loads(workflow_json)
    except Exception as e:
        return f"❌ JSON パースエラー: {e}"
    r = httpx.post(
        f"{N8N_BASE_URL}/workflows",
        headers=_headers(),
        json=wf,
        timeout=30
    )
    r.raise_for_status()
    d = r.json()
    return f"✅ ワークフロー作成完了: ID={d.get('id')} name={d.get('name')}"

if __name__ == "__main__":
    mcp.run()
