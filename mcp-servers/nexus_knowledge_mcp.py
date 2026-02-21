# ============================================================
# NEXUS Knowledge MCP Server (Zvec Edition) v2
# Port: 8765
#
# [変更点 v2]
# - WORKSPACE_DIR 環境変数でスキャン対象ルートを指定（デフォルト: PROJECT_main/）
# - スナップショット生成機能を廃止（肥大化の原因）
# - workspace_dir が mcp-servers/ を指すバグを修正
# - Knowledge/ (Zvecインデックス自体) をスキャン除外に追加
#
# [Usage Guide]
# 1. Scanning:
#    - MCP: call scan_project_structure()
#    - Scans are incremental. Only modified files are re-indexed.
# 2. Searching:
#    - MCP: call search_knowledge("query")
# 3. Directory Structure Search:
#    - search_knowledge("models directory structure")
#    - Filter: search_knowledge("models", entity_filter="directory_structure")
# ============================================================

import ast
import hashlib
import json
import logging
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Set

import zvec
from fastmcp import FastMCP
from zvec.extension import DefaultLocalDenseEmbedding

# ロギング設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger("nexus-knowledge")


class KnowledgeManager:
    """Zvecを使用した知識ベースを管理するクラス"""

    EXCLUDE_DIRS: Set[str] = {
        ".git", ".venv", "__pycache__", ".DS_Store", "node_modules", ".cache",
        ".mypy_cache", ".ruff_cache", ".pytest_cache", ".gemini", ".agent",
        "Qwen2.5-7B-Instruct", "Qwen2-VL-2B-Instruct-4bit",
        "models", "current_model", "huggingface", "downloads",
        # Knowledge ディレクトリ自体（zvec インデックスが入っているため除外）
        "Knowledge",
        "workspace", "temp_old_code", "temp_valid",
        "nexus_zvec_index", "nexus_knowledge_link", ".nexus_knowledge_link",
        "バックアップ", "ユーザーの個人的なフォルダ",
    }

    BINARY_EXTENSIONS: Set[str] = {
        '.png', '.jpg', '.jpeg', '.gif', '.pdf', '.zip', '.tar', '.gz', '.db',
        '.sqlite', '.parquet', '.safetensors', '.bin', '.pt', '.pth',
        '.lock', '.coverage',
    }

    def __init__(self, workspace_root: Path, knowledge_base_dir: Path):
        # workspace_root: スキャン対象（PROJECT_main/）
        # knowledge_base_dir: Zvecインデックスの保存先（Desktop/Knowledge/）
        self.workspace_dir = workspace_root
        self.knowledge_base_dir = knowledge_base_dir
        self.real_storage_path = self.knowledge_base_dir / "nexus_zvec_index"
        self.symlink_path = self.workspace_dir / ".nexus_knowledge_link"
        self.scan_metadata_file = self.real_storage_path / "scan_metadata.json"

        self.db: Optional[zvec.Collection] = None
        self.embed_model: Optional[DefaultLocalDenseEmbedding] = None

        self._init_resources()

    def _init_resources(self) -> None:
        """データベースと埋め込みモデルの初期化"""
        try:
            self.db = self._get_zvec_collection()
            self.embed_model = DefaultLocalDenseEmbedding()
        except Exception as e:
            logger.error(f"Failed to initialize KnowledgeManager resources: {e}")
            self.db = None
            self.embed_model = None

    def _get_zvec_collection(self) -> Optional[zvec.Collection]:
        """Zvecコレクションの初期化とシンボリックリンクの設定"""
        self.real_storage_path.parent.mkdir(parents=True, exist_ok=True)

        is_initialized = (self.real_storage_path / "LOCK").exists()

        if not is_initialized:
            logger.info("Initializing new Zvec index...")
            temp_init_path = self.workspace_dir / "temp_zvec_init"
            if temp_init_path.exists():
                shutil.rmtree(temp_init_path)

            try:
                schema = zvec.CollectionSchema(
                    name="nexus_knowledge",
                    fields=[
                        zvec.FieldSchema(name="source_type", data_type=zvec.DataType.STRING),
                        zvec.FieldSchema(name="source_path", data_type=zvec.DataType.STRING),
                        zvec.FieldSchema(name="content",     data_type=zvec.DataType.STRING),
                        zvec.FieldSchema(name="timestamp",   data_type=zvec.DataType.STRING),
                        zvec.FieldSchema(name="entity_names", data_type=zvec.DataType.STRING),
                        zvec.FieldSchema(name="metadata_json", data_type=zvec.DataType.STRING),
                    ],
                    vectors=[
                        zvec.VectorSchema(
                            name="dense_embedding",
                            data_type=zvec.DataType.VECTOR_FP32,
                            dimension=384,
                            index_param=zvec.HnswIndexParam(metric_type=zvec.MetricType.COSINE)
                        )
                    ]
                )
                option = zvec.CollectionOption(read_only=False, enable_mmap=True)
                zvec.create_and_open(path=str(temp_init_path), schema=schema, option=option)

                if self.real_storage_path.exists():
                    shutil.rmtree(self.real_storage_path)
                shutil.move(str(temp_init_path), str(self.real_storage_path))
                logger.info(f"Index moved to {self.real_storage_path}")

            except Exception as e:
                logger.error(f"Failed to initialize index: {e}")
                if temp_init_path.exists():
                    shutil.rmtree(temp_init_path)
                return None

        # シンボリックリンクのセットアップ
        if self.symlink_path.exists() or self.symlink_path.is_symlink():
            self.symlink_path.unlink()

        try:
            os.symlink(self.real_storage_path.resolve(), self.symlink_path)
            logger.info(f"Symlink created at {self.symlink_path}")
        except Exception as e:
            logger.error(f"Failed to create symlink: {e}")

        logger.info(f"Opening Zvec index via symlink {self.symlink_path}")
        option = zvec.CollectionOption(read_only=False, enable_mmap=True)
        return zvec.open(path=str(self.symlink_path), option=option)

    def _load_metadata(self) -> Dict[str, Any]:
        """メタデータの読み込み"""
        if self.scan_metadata_file.exists():
            try:
                return json.loads(self.scan_metadata_file.read_text(encoding='utf-8'))
            except Exception as e:
                logger.warning(f"Failed to load metadata: {e}")
                return {}
        return {}

    def _save_metadata(self, metadata: Dict[str, Any]) -> None:
        """メタデータの保存"""
        self.scan_metadata_file.parent.mkdir(parents=True, exist_ok=True)
        self.scan_metadata_file.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False),
            encoding='utf-8'
        )

    def scan_directory(self, target_dir: Path) -> str:
        """
        インクリメンタルスキャンを実行する:
        - メタデータとファイルのmtimeを比較。
        - 変更/新規ファイル: 古いチャンクを削除 -> 再インジェスト。
        - 削除ファイル: インデックスから削除。
        """
        if not self.db:
            return "[Error] Zvec DB unavailable."

        metadata = self._load_metadata()
        current_files: Dict[str, float] = {}

        stats = {"processed": 0, "skipped": 0, "deleted": 0, "errors": 0}
        logger.info(f"Starting incremental scan of {target_dir}...")

        # 1. ウォークと処理
        for root, dirs, files in os.walk(target_dir):
            # 除外ディレクトリのフィルタリング
            dirs[:] = [
                d for d in dirs
                if d not in self.EXCLUDE_DIRS
                and not any(ex in os.path.join(root, d) for ex in self.EXCLUDE_DIRS)
            ]

            for file in files:
                if file in self.EXCLUDE_DIRS or file.endswith(('.pyc', '.DS_Store')):
                    continue

                file_path = Path(root) / file

                # バイナリチェック
                if any(file.endswith(ext) for ext in self.BINARY_EXTENSIONS):
                    continue

                try:
                    try:
                        rel_path = str(file_path.relative_to(target_dir))
                    except ValueError:
                        rel_path = str(file_path.absolute())

                    mtime = file_path.stat().st_mtime
                    current_files[rel_path] = mtime

                    last_mtime = metadata.get(rel_path)

                    if last_mtime == mtime:
                        stats["skipped"] += 1
                        continue

                    if last_mtime is not None:
                        self.db.delete_by_filter(f'source_path = "{rel_path}"')

                    text = file_path.read_text(encoding='utf-8', errors='ignore')
                    if not text.strip():
                        continue

                    self._chunk_and_embed(rel_path, text)
                    metadata[rel_path] = mtime
                    stats["processed"] += 1

                    if (stats["processed"] + stats["skipped"]) % 50 == 0:
                        logger.info(f"Scanned {stats['processed'] + stats['skipped']} files...")

                except Exception as e:
                    logger.warning(f"Failed to ingest {file_path}: {e}")
                    stats["errors"] += 1

            # ディレクトリ構造自体のインデックス
            try:
                children = list(Path(root).iterdir())
                dir_mtime = max([p.stat().st_mtime for p in children] + [Path(root).stat().st_mtime]) if children else Path(root).stat().st_mtime

                try:
                    rel_dir_path = str(Path(root).relative_to(target_dir))
                except ValueError:
                    rel_dir_path = str(Path(root).absolute())

                if rel_dir_path == "." or rel_dir_path == str(target_dir):
                    rel_dir_path = "ROOT"

                last_dir_mtime = metadata.get(f"DIR:{rel_dir_path}")

                if last_dir_mtime != dir_mtime:
                    structure_text = self._index_directory_structure(Path(root))
                    if structure_text:
                        doc_id = hashlib.md5(f"DIR:{rel_dir_path}".encode()).hexdigest()
                        content = f"[Directory: {rel_dir_path}]\n[Type: Directory Structure]\n{structure_text}"

                        if self.embed_model:
                            vec = self.embed_model.embed(content)
                            doc = zvec.Doc(
                                id=doc_id,
                                vectors={"dense_embedding": vec},
                                fields={
                                    "source_type": "directory_structure",
                                    "source_path": rel_dir_path,
                                    "content": content,
                                    "timestamp": datetime.now().isoformat(),
                                    "entity_names": "directory_structure",
                                    "metadata_json": json.dumps({"type": "directory"})
                                }
                            )
                            self.db.upsert(doc)
                            metadata[f"DIR:{rel_dir_path}"] = dir_mtime
                            stats["processed"] += 1
            except Exception:
                pass

        # 2. 削除の処理
        deleted_paths = [p for p in metadata if p not in current_files and not p.startswith("DIR:")]
        for p in deleted_paths:
            try:
                self.db.delete_by_filter(f'source_path = "{p}"')
                del metadata[p]
                stats["deleted"] += 1
            except Exception as e:
                logger.warning(f"Failed to delete {p}: {e}")

        # 3. 保存と最適化
        self._save_metadata(metadata)
        try:
            self.db.optimize()
        except Exception:
            pass

        return f"""[OK] Incremental scan complete.
 - Scanned: {target_dir}
 - Processed (New/Modified): {stats['processed']}
 - Skipped (Unchanged): {stats['skipped']}
 - Deleted (Removed files): {stats['deleted']}
 - Errors: {stats['errors']}"""

    def search(self, query: str, limit: int = 5, path_filter: Optional[str] = None, entity_filter: Optional[str] = None) -> str:
        """知識ベースを検索する"""
        if not self.db or not self.embed_model:
            return "[Error] Zvec DB unavailable."

        filters = []
        if path_filter:
            filters.append(f'source_path LIKE "%{path_filter}%"')
        if entity_filter:
            filters.append(f'entity_names LIKE "%{entity_filter}%"')

        filter_str = " AND ".join(filters) if filters else None

        try:
            query_vec = self.embed_model.embed(query)
            results = self.db.query(
                vectors=zvec.VectorQuery(field_name="dense_embedding", vector=query_vec),
                topk=limit,
                filter=filter_str,
                output_fields=["content", "source_path", "entity_names"]
            )

            if not results:
                return "No results."

            formatted = [f"--- Results for '{query}' (Filter: {filter_str or 'None'}) ---"]
            for i, doc in enumerate(results):
                entities = doc.fields.get('entity_names', 'N/A')
                path = doc.fields.get('source_path')
                content = doc.fields.get('content', '').strip()
                formatted.append(f"[{i+1}] Source: {path}\nEntities: {entities}\n{content}")

            return "\n\n".join(formatted)
        except Exception as e:
            return f"[Error] Search failed: {e}"

    def _index_directory_structure(self, dir_path: Path) -> str:
        """ディレクトリ構造のテキスト表現を生成する"""
        items = []
        try:
            for item in dir_path.iterdir():
                if item.name.startswith(('.', '__')):
                    continue
                kind = "DIR " if item.is_dir() else "FILE"
                items.append(f"{kind}: {item.name}")
        except Exception:
            return ""

        if not items:
            return ""
        return "\n".join(sorted(items))

    def _chunk_and_embed(self, file_path: str, text: str) -> int:
        """テキストをチャンク化し、ASTメタデータと共にZvecにアップサートする"""
        if not self.db or not self.embed_model:
            return 0

        struct = CodeAnalyzer.analyze(file_path, text)
        entity_names = ",".join(struct["classes"] + struct["functions"])

        chunk_size = 1000
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        count = 0

        for i, chunk in enumerate(chunks):
            if not chunk.strip():
                continue

            header = f"[File: {file_path}]\n"
            if struct["classes"]:
                header += f"[Classes: {', '.join(struct['classes'][:5])}]\n"
            if struct["functions"]:
                header += f"[Functions: {', '.join(struct['functions'][:5])}]\n"

            contextual_chunk = f"{header}\n{chunk}"

            doc_id = hashlib.md5(f"{file_path}:{i}".encode()).hexdigest()
            vec = self.embed_model.embed(contextual_chunk)
            doc = zvec.Doc(
                id=doc_id,
                vectors={"dense_embedding": vec},
                fields={
                    "source_type": "file",
                    "source_path": file_path,
                    "content": contextual_chunk,
                    "timestamp": datetime.now().isoformat(),
                    "entity_names": entity_names,
                    "metadata_json": json.dumps(struct)
                }
            )
            self.db.upsert(doc)
            count += 1
        return count


# ── 共通ロジック ───────────────────────────────────────────────

class CodeAnalyzer:
    """Pythonコードの構造を解析するクラス（静的メソッドのみ）"""

    @staticmethod
    def analyze(file_path: str, text: str) -> Dict[str, Any]:
        """ASTを使用してPythonコードの構造を解析する"""
        if not file_path.endswith(".py"):
            return {"classes": [], "functions": [], "imports": []}

        try:
            tree = ast.parse(text)
            classes = []
            functions = []
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    bases = [ast.unparse(b) for b in node.bases]
                    classes.append({"name": node.name, "bases": bases})
                elif isinstance(node, ast.FunctionDef):
                    decos = [ast.unparse(d) for d in node.decorator_list]
                    functions.append({"name": node.name, "decorators": decos})

            imports = []
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for n in node.names:
                        imports.append(n.name)
                elif isinstance(node, ast.ImportFrom):
                    module = node.module if node.module else ""
                    for n in node.names:
                        imports.append(f"{module}.{n.name}" if module else n.name)

            return {
                "classes": [c["name"] for c in classes],
                "functions": [f["name"] for f in functions],
                "imports": list(set(imports)),
                "details": {"classes": classes, "functions": functions}
            }
        except Exception as e:
            logger.debug(f"AST analysis failed for {file_path}: {e}")
            return {"classes": [], "functions": [], "imports": []}


# ── MCPサーバーとツールの設定 ────────────────────────────────

mcp = FastMCP("NEXUS_Knowledge_Zvec")

# 環境変数 WORKSPACE_DIR からプロジェクトルートを取得
# デフォルトは PROJECT_main（このファイルの2つ上のディレクトリ）
_workspace_dir = Path(os.environ.get("WORKSPACE_DIR", str(Path(__file__).parent.parent)))
_knowledge_dir = Path(os.environ.get(
    "KNOWLEDGE_DIR",
    str(Path.home() / "Desktop" / "Knowledge")
))

logger.info(f"WORKSPACE_DIR: {_workspace_dir}")
logger.info(f"KNOWLEDGE_DIR: {_knowledge_dir}")

manager = KnowledgeManager(workspace_root=_workspace_dir, knowledge_base_dir=_knowledge_dir)


@mcp.tool()
async def ingest_document(file_path: str) -> str:
    """Read a file, embed it, and store it in Zvec knowledge base.
    file_path: WORKSPACE_DIR からの相対パス
    """
    full_path = manager.workspace_dir / file_path
    if not full_path.exists():
        return f"[Error] File not found: {full_path}"

    try:
        text = full_path.read_text(encoding='utf-8', errors='ignore')
        if not text.strip():
            return "[Warn] Empty file."

        count = manager._chunk_and_embed(file_path, text)
        if manager.db:
            manager.db.optimize()
        return f"[OK] Ingested {file_path} ({count} chunks)."
    except Exception as e:
        return f"[Error] Ingestion failed: {e}"


@mcp.tool()
async def scan_project_structure(root_path: Optional[str] = None) -> str:
    """Recursively scan project files and ingest them into Zvec (Incremental).

    root_path: WORKSPACE_DIR からの相対パス。指定しない場合は WORKSPACE_DIR 全体をスキャン。
    """
    if root_path is None:
        target_dir = manager.workspace_dir
    else:
        target_dir = manager.workspace_dir / root_path

    if not target_dir.exists():
        return f"[Error] Directory not found: {target_dir}"

    return manager.scan_directory(target_dir)


@mcp.tool()
async def search_knowledge(
    query: str,
    limit: int = 5,
    path_filter: Optional[str] = None,
    entity_filter: Optional[str] = None
) -> str:
    """Search Zvec knowledge base for relevant information.

    query: 検索クエリ
    limit: 最大結果数（デフォルト5）
    path_filter: パスで絞り込み（例: "mcp-servers"）
    entity_filter: エンティティ名で絞り込み（例: "directory_structure"）
    """
    return manager.search(query, limit, path_filter, entity_filter)


if __name__ == "__main__":
    logger.info("Starting NEXUS Knowledge MCP (Stdio Mode)...")
    mcp.run()
