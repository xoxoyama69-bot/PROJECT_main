import os
import subprocess

def sync_logs():
    source_dir = "/Users/yamaguchinaoyuki/.gemini/antigravity/brain/"
    dest_dir = "/Users/yamaguchinaoyuki/Documents/Obsidian/knowledge_base/gemini"
    
    # 指摘に基づき、フルコピーではなく増分同期(rsync)を使用してSSDとCPUを保護
    # フォルダがなければ作成
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir, exist_ok=True)
    
    try:
        # -a: アーカイブモード, -v: 詳細表示, --delete: 同期元にないファイルを削除
        # 最後に / をつけることでディレクトリの中身を同期
        subprocess.run(["rsync", "-av", "--delete", source_dir, dest_dir], check=True)
        print(f"[*] Sync completed to: {dest_dir}")
    except Exception as e:
        print(f"[!] Sync failed: {e}")

if __name__ == "__main__":
    sync_logs()
