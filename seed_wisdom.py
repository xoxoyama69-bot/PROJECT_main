#!/usr/bin/env python3
import sys
import os
import requests
import json

# ============================================================
# NEXUS Seed Wisdom Tool
# ============================================================

LETTA_URL = "http://localhost:8283"
AGENT_ID = "agent-2accaab3-db76-42e3-a702-783cf0265f51"  # NEXUS_Master_Brain

def chat_mode():
    print("✨ Entering Interactive Wisdom Seeding Mode")
    print("Type your message to the AI. Type 'exit' or 'quit' to stop.\n")
    
    while True:
        try:
            user_input = input("👤 You: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit"]:
                break
                
            send_to_letta(user_input, "interactive_session")
        except KeyboardInterrupt:
            break
    print("\n👋 Exiting Interactive Mode.")

def send_to_letta(content, source_name):
    # プロンプトの構築
    prompt = f"""以下は、ユーザーからの直接的な入力（知恵の種）です。
この対話を通じて、ユーザーの意図を汲み取り、重要なエッセンスを抽出してください。
必要に応じて、あなたの長期記憶（Archival Memory）に保存してください。

---
ソース: {source_name}
内容:
{content}
---

この入力から何を感じ、どのような知恵を得ましたか？"""

    url = f"{LETTA_URL}/v1/agents/{AGENT_ID}/messages"
    payload_input = {"input": prompt}

    try:
        print("⏳ AI is thinking...")
        response = requests.post(url, json=payload_input, timeout=300)
        
        if response.status_code == 200:
            result = response.json()
            messages = result.get("messages", [])
            for msg in messages:
                if msg.get("message_type") == "assistant_message":
                    print(f"\n✨ AI: {msg.get('content')}\n")
        else:
            print(f"⚠️ Error (Status {response.status_code}): {response.text}")

    except requests.exceptions.Timeout:
        print("⏳ Processing in background (timeout)...")
    except Exception as e:
        print(f"❌ Connection Error: {e}")

def seed_wisdom(file_path):
    # 1. ファイルの読み込み
    abs_path = os.path.abspath(file_path)
    if not os.path.exists(abs_path):
        print(f"❌ Error: File not found at {abs_path}")
        return

    try:
        with open(abs_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return

    filename = os.path.basename(abs_path)
    print(f"🌱 Seeding wisdom from: {filename}...")
    send_to_letta(content, filename)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        chat_mode()
    else:
        seed_wisdom(sys.argv[1])
