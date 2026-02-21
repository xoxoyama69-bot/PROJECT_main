#!/bin/bash
# ============================================================
# NEXUS Brain — Qwen2.5-7B-Instruct 起動スクリプト
#
# モデル仕様:
#   - type: qwen2 (テキスト専用 LLM)
#   - params: 7B (fp16/bf16、量子化なし → 約14GB VRAM使用)
#   - hidden_size: 3584, layers: 28
#   - 機能: テキスト生成・会話・コード・ツール使用
#   - 注意: メインモデル(Qwen3-30B 8bit)との同時起動は
#           Apple Silicon のメモリ上限により困難な場合あり
# ============================================================

set -euo pipefail

PROJECT_ROOT="/Users/yamaguchinaoyuki/Desktop/PROJECT_main"
VENV_BIN="${PROJECT_ROOT}/.venv/bin"
MODEL_PATH="${PROJECT_ROOT}/core-brain/Qwen2.5-7B-Instruct"

# このモデル専用のポート (メインの8000とは別)
PORT=8002
LOG_FILE="${PROJECT_ROOT}/workspace/log/qwen25_server.log"

echo "╔══════════════════════════════════════════╗"
echo "║   NEXUS Sub — Qwen2.5-7B-Instruct       ║"
echo "║   Mode: LLM (Text only)                  ║"
echo "╚══════════════════════════════════════════╝"

# --- 前処理: ポート衝突解消 ---
if lsof -ti:${PORT} > /dev/null 2>&1; then
  echo "[!] Port ${PORT} is occupied. Clearing..."
  lsof -ti:${PORT} | xargs kill -9 2>/dev/null || true
  sleep 1
fi

mkdir -p "$(dirname ${LOG_FILE})"
cd "${PROJECT_ROOT}"
unset VIRTUAL_ENV 2>/dev/null || true

echo "[*] Model : ${MODEL_PATH}"
echo "[*] Port  : ${PORT}"
echo "[*] Mode  : LLM (Text)"
echo ""
echo "[!] 注意: このモデルは fp16 約14GB を使用します。"
echo "    メインモデル(30B 8bit ~15GB)との同時起動は"
echo "    計約29GB → M1 Max 64GB なら動作可能ですが"
echo "    他のプロセスが多い場合は起動前にメインを停止してください。"
echo ""

# --- 起動 ---
# tool-call-parser: Qwen2.5-Instruct はツール使用をサポート
# port 8002 でメインモデル(8000)・VLモデル(8001)とは分離
"${VENV_BIN}/python" -m vllm_mlx.server \
  --model "${MODEL_PATH}" \
  --port ${PORT} \
  --max-tokens 8192 \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --host 0.0.0.0 \
  2>&1 | tee "${LOG_FILE}"
