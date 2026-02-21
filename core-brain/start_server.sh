#!/bin/bash
# ============================================================
# NEXUS Brain Layer — vllm-mlx Server Launcher
# M1 Max/Ultra 64GB 最適化構成
# ============================================================

set -euo pipefail

# --- パス設定 ---
PROJECT_ROOT="/Users/yamaguchinaoyuki/Desktop/PROJECT_main"
BRAIN_DIR="${PROJECT_ROOT}/core-brain"
VENV_BIN="${PROJECT_ROOT}/.venv/bin"
MODEL_PATH="${BRAIN_DIR}/current_model"
PORT=8000

echo "╔══════════════════════════════════════════╗"
echo "║   NEXUS Brain — Qwen3-Coder-30B (8bit)  ║"
echo "╚══════════════════════════════════════════╝"

# --- 前処理: ポート衝突解消 ---
if lsof -ti:${PORT} > /dev/null 2>&1; then
  echo "[!] Port ${PORT} is occupied. Clearing..."
  lsof -ti:${PORT} | xargs kill -9 2>/dev/null || true
  sleep 1
fi

# --- 環境初期化 ---
cd "${PROJECT_ROOT}"
unset VIRTUAL_ENV 2>/dev/null || true

echo "[*] Model: $(readlink -f ${MODEL_PATH} 2>/dev/null || echo ${MODEL_PATH})"
echo "[*] Port:  ${PORT}"
echo "[*] Cache: 75% (48GB target)"
echo ""

# --- 1. Letta Server (Memory) 起動 ---
# Docker側の nexus-letta-pg (localhost:5433) に接続
export LETTA_PG_URI="postgresql+asyncpg://letta:letta_pass@localhost:5433/letta"
# 簡易的な待機処理
echo "[1/3] Waiting for Letta DB..."
until nc -z localhost 5433; do sleep 1; done

echo "[1/3] Starting Letta Server..."
"${VENV_BIN}/letta" server --port 8283 > "${PROJECT_ROOT}/workspace/log/letta.log" 2>&1 &
LETTA_PID=$!
sleep 5

# --- 2. Nexus MCP Servers (Knowledge & Memory) 起動 ---
# NANObot (Docker) からの接続を許可するため HTTP モードで起動
KNOWLEDGE_MCP_PORT=8765
MEMORY_MCP_PORT=8766

echo "[2/3] Starting Nexus Knowledge MCP (Zvec)..."
"${VENV_BIN}/fastmcp" run "${PROJECT_ROOT}/mcp-servers/nexus_knowledge_mcp.py" \
  --transport http \
  --port ${KNOWLEDGE_MCP_PORT} \
  > "${PROJECT_ROOT}/workspace/log/knowledge_mcp.log" 2>&1 &
KNOWLEDGE_PID=$!

echo "[2.5/3] Starting Nexus Memory MCP (Letta)..."
"${VENV_BIN}/fastmcp" run "${PROJECT_ROOT}/mcp-servers/nexus_memory_mcp.py" \
  --transport http \
  --port ${MEMORY_MCP_PORT} \
  > "${PROJECT_ROOT}/workspace/log/memory_mcp.log" 2>&1 &
MEMORY_PID=$!

# ポートの待機
echo "[*] Waiting for MCP servers to be ready..."
until nc -z localhost ${KNOWLEDGE_MCP_PORT}; do sleep 1; done
until nc -z localhost ${MEMORY_MCP_PORT}; do sleep 1; done

# --- 3. vllm-mlx 起動（PRO仕様） ---
# 1. --tool-call-parser: vllm_mlx内部に新規登録した "qwen3_coder" を指定
# 2. --cache-memory-percent 0.75: M1 64GB環境で安定性を確保する黄金比
# 3. --host 0.0.0.0: Docker(Body)からのアクセスを許可
# 4. --max-num-seqs 8: 同時処理数を制限し安定性を確保
# 5. --max-tokens 32768: 長いコード生成に対応
"${VENV_BIN}/vllm-mlx" serve "${MODEL_PATH}" \
  --host 0.0.0.0 \
  --port ${PORT} \
  --enable-prefix-cache \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --cache-memory-percent 0.75 \
  --max-num-seqs 8 \
  --max-tokens 32768 \
  --stream-interval 1

# --- クリーンアップ ---
kill ${LETTA_PID} ${KNOWLEDGE_PID} ${MEMORY_PID} 2>/dev/null || true
echo "[*] Gateway shutdown."