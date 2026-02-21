import pytest
import os
import json
import shutil
from pathlib import Path
from unittest.mock import MagicMock, patch
from nexus_knowledge_mcp import KnowledgeManager, CodeAnalyzer

@pytest.fixture
def temp_workspace(tmp_path):
    """テスト用のテンポラリワークスペースを作成"""
    workspace = tmp_path / "project"
    workspace.mkdir()
    
    # テスト用のファイル作成
    test_file = workspace / "test.py"
    test_file.write_text("def hello():\n    print('world')", encoding='utf-8')
    
    return workspace

@pytest.fixture
def mock_zvec():
    """zvec 関連のモックを作成"""
    with patch('zvec.open') as mock_open, \
         patch('zvec.create_and_open') as mock_create, \
         patch('zvec.CollectionSchema') as mock_schema, \
         patch('zvec.extension.DefaultLocalDenseEmbedding') as mock_embed:
        
        # モックの動作設定
        mock_db = MagicMock()
        mock_open.return_value = mock_db
        mock_create.return_value = mock_db
        
        mock_embed_instance = MagicMock()
        mock_embed_instance.embed.return_value = [0.1] * 384
        mock_embed.return_value = mock_embed_instance
        
        yield {
            'db': mock_db,
            'embed': mock_embed_instance,
            'open': mock_open,
            'create': mock_create
        }

def test_knowledge_manager_init(temp_workspace, mock_zvec):
    """初期化のテスト"""
    with patch('os.symlink'): # シンボリックリンク作成をモック
        manager = KnowledgeManager(temp_workspace)
        assert manager.workspace_dir == temp_workspace
        assert manager.db is not None
        assert manager.embed_model is not None

def test_scan_directory_new_file(temp_workspace, mock_zvec):
    """新規ファイルのスキャンテスト"""
    with patch('os.symlink'), patch.object(KnowledgeManager, '_create_project_snapshot'):
        manager = KnowledgeManager(temp_workspace)
        
        # スキャン実行
        result = manager.scan_directory(temp_workspace)
        
        assert "Processed (New/Modified): 1" in result or "Processed (New/Modified): 2" in result # 1 file + 1 dir structure
        assert mock_zvec['db'].upsert.called

def test_search_knowledge(temp_workspace, mock_zvec):
    """検索機能のテスト"""
    with patch('os.symlink'):
        manager = KnowledgeManager(temp_workspace)
        
        # 検索結果のモック
        mock_doc = MagicMock()
        mock_doc.fields = {
            'content': 'test content',
            'source_path': 'test.py',
            'entity_names': 'hello'
        }
        mock_zvec['db'].query.return_value = [mock_doc]
        
        result = manager.search("hello")
        
        assert "test content" in result
        assert "test.py" in result

def test_code_analyzer():
    """CodeAnalyzer のテスト"""
    code = "class MyClass:\n    def my_func(self):\n        pass"
    result = CodeAnalyzer.analyze("test.py", code)
    
    assert "MyClass" in result["classes"]
    assert "my_func" in result["functions"]

def test_metadata_persistence(temp_workspace, mock_zvec):
    """メタデータの永続化テスト"""
    with patch('os.symlink'), patch.object(KnowledgeManager, '_create_project_snapshot'):
        manager = KnowledgeManager(temp_workspace)
        
        # メタデータの保存
        test_metadata = {"test.py": 1234.5}
        manager._save_metadata(test_metadata)
        
        # メタデータの読み込み
        loaded = manager._load_metadata()
        assert loaded == test_metadata

def test_scan_directory_with_deletion(temp_workspace, mock_zvec):
    """ファイル削除時のスキャンテスト"""
    with patch('os.symlink'), patch.object(KnowledgeManager, '_create_project_snapshot'):
        manager = KnowledgeManager(temp_workspace)
        manager.scan_directory(temp_workspace)
        (temp_workspace / "test.py").unlink()
        result = manager.scan_directory(temp_workspace)
        assert "Deleted (Removed files): 1" in result
        assert mock_zvec['db'].delete_by_filter.called

def test_binary_file_exclusion(temp_workspace, mock_zvec):
    """バイナリファイルが除外されるかのテスト"""
    with patch('os.symlink'), patch.object(KnowledgeManager, '_create_project_snapshot'):
        manager = KnowledgeManager(temp_workspace)
        bin_file = temp_workspace / "image.png"
        bin_file.write_bytes(b"\x89PNG\r\n\x1a\n")
        result = manager.scan_directory(temp_workspace)
        # 1 file(test.py) + 1 dir(ROOT) = 2 processed. image.png should be ignored.
        assert "Processed (New/Modified): 2" in result

def test_create_project_snapshot(temp_workspace, mock_zvec):
    """スナップショット作成のテスト"""
    with patch('os.symlink'):
        manager = KnowledgeManager(temp_workspace)
        snapshot_file = manager._create_project_snapshot(temp_workspace)
        assert snapshot_file.exists()
        content = snapshot_file.read_text()
        assert "## Directory Structure" in content
        assert "test.py" in content

def test_chunk_and_embed_empty_text(temp_workspace, mock_zvec):
    """空テキストのチャンク処理テスト"""
    with patch('os.symlink'):
        manager = KnowledgeManager(temp_workspace)
        count = manager._chunk_and_embed("empty.txt", "")
        assert count == 0

def test_init_resources_failure(temp_workspace):
    """リソース初期化失敗時のテスト"""
    with patch('zvec.open', side_effect=Exception("DB Error")),          patch('os.symlink'):
        manager = KnowledgeManager(temp_workspace)
        assert manager.db is None
        assert manager.embed_model is None
