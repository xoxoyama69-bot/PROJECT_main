#!/usr/bin/env python3
# ============================================================
# NEXUS Memory MCP Server (Letta Edition)
# Port: 8766
# ============================================================

import logging
import os
import sys
from typing import Optional

from fastmcp import FastMCP
from letta_client import Letta

# ロギング設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger("nexus-memory")

class MemoryManager:
    """Lettaを使用したエージェントメモリを管理するクラス"""

    def __init__(self, letta_url: str):
        self.letta_url = letta_url
        self.client: Optional[Letta] = None
        self._init_client()

    def _init_client(self) -> None:
        """Lettaクライアントの初期化"""
        try:
            self.client = Letta(base_url=self.letta_url)
            # 接続確認（オプション）
            # self.client.agents.list()
            logger.info(f"Connected to Letta server at {self.letta_url}")
        except Exception as e:
            logger.warning(f"Letta server not reachable at {self.letta_url}: {e}")
            self.client = None

    def is_available(self) -> bool:
        return self.client is not None

# ── ツール定義 ───────────────────────────────────────────────

    def update_core_memory(self, agent_id: str, section: str, content: str) -> str:
        """エージェントのコアメモリ（Persona/Human）を更新する"""
        if not self.client:
            return "[Error] Letta unavailable."
        try:
            # 最新の SDK では sections 経由で更新する場合がある。
            # また、セクション名（persona/human）を小文字にする必要がある。
            section = section.lower()
            self.client.agents.update(
                agent_id=agent_id,
                memory={section: content}
            )
            return f"[OK] Updated core memory section '{section}'."
        except Exception as e:
            return f"[Error] Update failed: {e}"

    def ingest_file(self, agent_id: str, file_path: str) -> str:
        """ファイルを読み込み、エージェントのアーカイブメモリに注入する"""
        if not self.client:
            return "[Error] Letta unavailable."
        
        target_path = os.path.abspath(file_path)
        if not os.path.exists(target_path):
            return f"[Error] File not found: {target_path}"
            
        try:
            with open(target_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            filename = os.path.basename(target_path)
            self.client.agents.passages.create(
                agent_id=agent_id,
                text=content,
                tags=[f"file:{filename}", "source:knowledge_base"]
            )
            return f"[OK] Ingested '{filename}' into Archival Memory."
        except Exception as e:
            return f"[Error] Ingestion failed: {e}"

    def list_agents(self) -> str:
        """利用可能なLettaエージェントを表示する"""
        if not self.client:
            return "[Error] Letta unavailable."
        try:
            agents = self.client.agents.list()
            if not agents:
                return "No agents found."
            return "\n".join([f"- {a.name} (ID: {a.id})" for a in agents])
        except Exception as e:
            return f"[Error] List agents failed: {e}"

    def list_models(self) -> str:
        """Lettaで利用可能なLLMモデルを表示する"""
        if not self.client:
            return "[Error] Letta unavailable."
        try:
            models = self.client.models.list()
            if not models:
                return "No models found."
            
            model_list = []
            for m in models:
                handle = getattr(m, 'handle', None)
                if handle:
                    model_list.append(handle)
                    continue
                name = getattr(m, 'model', None) or getattr(m, 'name', str(m))
                provider = getattr(m, 'provider', None) or getattr(m, 'model_endpoint_type', None)
                model_list.append(f"{provider}/{name}" if provider else name)
            
            return "\n".join([f"- {name}" for name in model_list])
        except Exception as e:
            return f"[Error] List models failed: {e}"

    def create_local_agent(self, name: str, system_prompt: str = "You are a helpful assistant.") -> str:
        """ローカルの vllm-mlx サーバーを使用したエージェントを作成する"""
        if not self.client:
            return "[Error] Letta unavailable."
        try:
            # Letta SDK の型定義に合わせる（llm_config は dict ではなく LlmConfigParam オブジェクトが必要な場合がある）
            # ここでは dict で渡すが、キー名を最新に合わせる
            from letta_client import LLMConfig
            llm_config = LLMConfig(
                model="vllm-mlx",
                model_endpoint="http://localhost:4000/v1",
                model_endpoint_type="openai",
                api_key="sk-no-key-needed",
                context_window=32768
            )
            agent = self.client.agents.create(
                name=name,
                system=system_prompt,
                llm_config=llm_config
            )
            return f"[OK] Created local agent '{agent.name}' (ID: {agent.id}) using vllm-mlx."
        except Exception as e:
            return f"[Error] Create agent failed: {e}"

    def send_message(self, agent_id: str, message: str) -> str:
        """エージェントにメッセージを送信し、思考とメモリ形成を促す"""
        if not self.client:
            return "[Error] Letta unavailable."
        try:
            response = self.client.agents.messages.create(
                agent_id=agent_id,
                input=message
            )
            return str(response)
        except Exception as e:
            return f"[Error] Send message failed: {e}"

# ── MCPサーバーとツールの設定 ────────────────────────────────

mcp = FastMCP("NEXUS_Memory_Letta")
letta_url = os.getenv("LETTA_URL", "http://localhost:8283")
manager = MemoryManager(letta_url)

@mcp.tool()
async def update_core_memory(agent_id: str, section: str, content: str) -> str:
    """Update the agent's Core Memory (Persona or Human)."""
    return manager.update_core_memory(agent_id, section, content)

@mcp.tool()
async def ingest_file_to_memory(agent_id: str, file_path: str) -> str:
    """Read a file and inject it into the agent's Archival Memory."""
    return manager.ingest_file(agent_id, file_path)

@mcp.tool()
async def list_agents() -> str:
    """List available Letta agents."""
    return manager.list_agents()

@mcp.tool()
async def list_models() -> str:
    """List available LLM models in Letta."""
    return manager.list_models()

@mcp.tool()
async def create_local_agent(name: str, system_prompt: str = "You are a helpful assistant.") -> str:
    """Create a new Letta agent using the LOCAL vllm-mlx server."""
    return manager.create_local_agent(name, system_prompt)

@mcp.tool()
async def send_message(agent_id: str, message: str) -> str:
    """Send a message to a Letta agent to trigger thinking and memory formation."""
    return manager.send_message(agent_id, message)


# ============================================================
# Right Brain ツール群
# 役割: 人格・文脈・経験 の記憶と想起
# ============================================================

NEXUS_BRAIN_AGENT_ID = os.getenv(
    "NEXUS_BRAIN_AGENT_ID",
    "agent-2accaab3-db76-42e3-a702-783cf0265f51"
)
PERSONA_BLOCK_LABEL = "persona"


@mcp.tool()
async def remember_experience(
    content: str,
    kind: str = "experience",
    agent_id: Optional[str] = None
) -> str:
    """
    [Right Brain] 経験・失敗・教訓・好み・目的を記録する（自律的な記憶の書き換え）。

    kind: "experience" | "lesson" | "goal" | "preference"
    content: 記録する内容（自然文でOK）
    agent_id: 省略時は NEXUS_Master_Brain を使用

    例:
      remember_experience("Dockerネットワーク問題はhost.docker.internalで解決できる", kind="lesson")
      remember_experience("ユーザーは簡潔な説明を好む", kind="preference")
      remember_experience("MCPサーバーのパス修正を完了", kind="experience")
    """
    if not manager.client:
        return "[Error] Letta unavailable."

    aid = agent_id or NEXUS_BRAIN_AGENT_ID
    tag_map = {
        "experience": "[EXPERIENCE]",
        "lesson":     "[LESSON]",
        "goal":       "[GOAL]",
        "preference": "[PREFERENCE]",
    }
    tag_label = tag_map.get(kind.lower(), "[EXPERIENCE]")

    from datetime import datetime
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    tagged_text = f"{tag_label} [{ts}] {content}"

    try:
        manager.client.agents.passages.create(
            agent_id=aid,
            text=tagged_text,
            tags=[kind.lower(), "right_brain"]
        )
        return f"[OK] Archived: {tag_label} → {content[:80]}..."
    except Exception as e:
        return f"[Error] remember_experience failed: {e}"


@mcp.tool()
async def recall_memory(
    query: str,
    limit: int = 5,
    kind: Optional[str] = None,
    agent_id: Optional[str] = None
) -> str:
    """
    [Right Brain] 「あの時どうやって解決したっけ？」— 過去の経験・教訓を想起する。

    query: 検索したい内容（自然文でOK）
    limit: 最大件数 (デフォルト5)
    kind: "experience" | "lesson" | "goal" | "preference" | None(全て)
    agent_id: 省略時は NEXUS_Master_Brain を使用
    """
    if not manager.client:
        return "[Error] Letta unavailable."

    aid = agent_id or NEXUS_BRAIN_AGENT_ID

    try:
        # kind フィルタを search クエリに組み込む
        search_query = f"[{kind.upper()}] {query}" if kind else query

        passages = manager.client.agents.passages.list(
            agent_id=aid,
            search=search_query,
            limit=limit
        )

        if not passages:
            return f"「{query}」に関する記憶は見つかりませんでした。"

        lines = [f"=== 記憶想起: '{query}' ==="]
        for i, p in enumerate(passages, 1):
            lines.append(f"\n[{i}] {p.text}")
        return "\n".join(lines)
    except Exception as e:
        return f"[Error] recall_memory failed: {e}"


@mcp.tool()
async def update_persona(
    persona_text: str,
    agent_id: Optional[str] = None
) -> str:
    """
    [Right Brain] 人格・好み・行動原則を更新する（自律的な自己改善）。

    persona_text: 新しい人格設定テキスト（Markdownでも自然文でも可）
    agent_id: 省略時は NEXUS_Master_Brain を使用

    例:
      update_persona("## 好み\\n- 簡潔さを優先\\n- 日本語で丁寧に話す\\n## 現在の目標\\n- MCP統合の完成")
    """
    if not manager.client:
        return "[Error] Letta unavailable."

    aid = agent_id or NEXUS_BRAIN_AGENT_ID

    try:
        # 既存の Persona ブロックがあれば更新、なければ作成
        existing_blocks = list(manager.client.blocks.list(
            label=PERSONA_BLOCK_LABEL,
            templates_only=False
        ))

        # agent に紐づいたブロックを探す
        agent_persona_blocks = [b for b in existing_blocks if PERSONA_BLOCK_LABEL in (b.label or "")]

        if agent_persona_blocks:
            block_id = agent_persona_blocks[0].id
            manager.client.blocks.update(block_id, value=persona_text)
            action = "更新"
        else:
            # 新規作成して agent にアタッチ
            new_block = manager.client.blocks.create(
                label=PERSONA_BLOCK_LABEL,
                value=persona_text,
                tags=["right_brain", "persona"],
                description="NEXUS Right Brain - 人格・好み・行動原則"
            )
            manager.client.agents.blocks.attach(
                agent_id=aid,
                block_id=new_block.id
            )
            action = "作成"

        return f"[OK] Persona ブロックを{action}しました。\n\n設定内容（先頭200文字）:\n{persona_text[:200]}"
    except Exception as e:
        return f"[Error] update_persona failed: {e}"


@mcp.tool()
async def get_persona(agent_id: Optional[str] = None) -> str:
    """
    [Right Brain] 現在の人格設定（Persona）を表示する。
    agent_id: 省略時は NEXUS_Master_Brain を使用
    """
    if not manager.client:
        return "[Error] Letta unavailable."

    aid = agent_id or NEXUS_BRAIN_AGENT_ID

    try:
        # blocks.list で label=persona を検索
        blocks = list(manager.client.blocks.list(label=PERSONA_BLOCK_LABEL))
        if blocks:
            b = blocks[0]
            return f"=== 現在の Persona ===\n\n{b.value}"

        # フォールバック: agent のシステムプロンプト先頭を返す
        agent = manager.client.agents.retrieve(aid)
        sys_prompt = getattr(agent, "system", "") or ""
        if sys_prompt:
            return f"=== System Prompt (Persona未設定) ===\n\n{sys_prompt[:500]}"
        return "Persona は未設定です。update_persona() で設定してください。"
    except Exception as e:
        return f"[Error] get_persona failed: {e}"


@mcp.tool()
async def reflect(
    context: str = "",
    agent_id: Optional[str] = None
) -> str:
    """
    [Right Brain] NEXUS_Master_Brain に省察を促し、自律的な記憶形成・自己改善を行う。

    context: 振り返るべき文脈・出来事（省略可）
    agent_id: 省略時は NEXUS_Master_Brain を使用

    このツールを呼ぶと:
    1. エージェントが受け取った文脈を内部で思考する
    2. 重要な気づきを自律的に Archival Memory に記録する
    3. 次の行動に活かせる知見を返す
    """
    if not manager.client:
        return "[Error] Letta unavailable."

    aid = agent_id or NEXUS_BRAIN_AGENT_ID

    reflection_prompt = (
        "以下の文脈について深く省察し、重要な教訓・改善点・次のアクションを日本語で簡潔に述べてください。"
        "また、特に重要な知見は自律的にアーカイブメモリに記録してください。\n\n"
        f"文脈:\n{context}" if context
        else "今日の作業を振り返り、重要な教訓・発見・改善点を日本語で簡潔にまとめてください。"
    )

    return manager.send_message(aid, reflection_prompt)


if __name__ == "__main__":
    logger.info("Starting NEXUS Memory MCP (Stdio Mode)...")
    mcp.run()

