#!/bin/bash
# ============================================================
# NEXUS Brain — Qwen2-VL-2B-Instruct-4bit 起動スクリプト
#
# モデル仕様:
#   - type: qwen2_vl (Vision-Language Model / MLLM)
#   - params: 2B (4bit量子化)
#   - hidden_size: 1536, layers: 28
#   - 機能: テキスト + 画像入力対応
#   - 起動方法: vllm-mlx --mllm フラグが必須
# ============================================================

set -euo pipefail

PROJECT_ROOT="/Users/yamaguchinaoyuki/Desktop/PROJECT_main"
VENV_BIN="${PROJECT_ROOT}/.venv/bin"
MODEL_PATH="${PROJECT_ROOT}/core-brain/Qwen2-VL-2B-Instruct-4bit"

# このモデル専用のポート (メインの8000とは別)
PORT=8001
LOG_FILE="${PROJECT_ROOT}/workspace/log/vl_server.log"

echo "╔══════════════════════════════════════════╗"
echo "║   NEXUS Vision — Qwen2-VL-2B (4bit)     ║"
echo "║   Mode: MLLM (Text + Image)              ║"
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
echo "[*] Mode  : MLLM (Vision-Language)"
echo ""

# --- 起動 ---
# --mllm : Vision-Language モードで強制起動 (qwen2_vl に必須)
# port 8001 でメインモデル (8000) とは分離して起動
"${VENV_BIN}/python" -m vllm_mlx.server \
  --model "${MODEL_PATH}" \
  --port ${PORT} \
  --mllm \
  --max-tokens 4096 \
  --host 0.0.0.0 \
  2>&1 | tee "${LOG_FILE}"
