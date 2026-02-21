---
description: MLXモデルのAPO（API Plug-in Object）モジュール化プロセス
---

# MLXモデルのAPO（API Plug-in Object）モジュール化プロセス

## 0. アーキテクチャ設計とユーザー意図

このプロジェクトは、**「誰でも簡単にMLXモデルを管理・運用できる基盤」** を目指しています。

- **ユーザー・エントリポイント**: ルートにある `dashboard` コマンド（シェルスクリプト）
- **管理メカニズム**: `mlx-model-hub/dashboard.py` が各モデルのディレクトリをスキャンし、サーバーの起動・停止・チャット検証を一元管理
- **APOの役割**: 個々のモデルの特性を、共通のインターフェース経由で `dashboard.py` に繋ぎこむための「プラグイン」

### 参照資料
- 設計・環境分析レポート: `/Users/yamaguchinaoyuki/Desktop/OpenClaw_Project/ENVIRONMENT_ANALYSIS_REPORT.md`
- プロジェクト資料: `/Users/yamaguchinaoyuki/Desktop/PROJECT_main/ナレッジ・ベース (Knowledge)/資料.md`

---

## 1. 調査フェーズ（Analysis）

### 1.1 モデルの保存場所を特定

Hugging Face のモデルは **2つの保存先** があります：

#### パターンA: プロジェクトフォルダに直接配置
```
/Users/yamaguchinaoyuki/Desktop/PROJECT_main/mlx-model-hub/Qwen2.5-7B-Instruct/
├── config.json
├── tokenizer.json
├── model-00001-of-00004.safetensors
└── ...
```

#### パターンB: Hugging Face キャッシュ（snapshots）
```
~/.cache/huggingface/hub/models--mlx-community--Qwen3-Coder-30B-A3B-Instruct-4bit/
├── blobs/                    # 実データ（SHA256ハッシュ名）
└── snapshots/
    └── 6e302ea604ad.../      # コミットハッシュ
        ├── config.json -> ../../blobs/...
        ├── tokenizer.json -> ../../blobs/...
        └── model-*.safetensors -> ../../blobs/...
```

**重要な違い**:
- **パターンA**: ファイルが直接存在
- **パターンB**: ファイルは `blobs/` へのシンボリックリンク

### 1.2 モデルの「智（知能）」を理解する

**必ず確認すべきファイル**:

#### `config.json` - モデルのアーキテクチャ
```json
{
  "architectures": ["Qwen3MoeForCausalLM"],
  "model_type": "qwen3_moe",
  "num_hidden_layers": 48,
  "quantization": {"bits": 4}
}
```

**確認ポイント**:
- `architectures`: モデルの種類（MoE、Vision など）
- `quantization`: 量子化の有無（4-bit, 8-bit）
- `max_position_embeddings`: 最大コンテキスト長

#### `generation_config.json` - 公式推奨パラメータ
```json
{
  "temperature": 0.7,
  "top_p": 0.8,
  "top_k": 20,
  "repetition_penalty": 1.05
}
```

**重要**: これが**製作者の意図**です。必ず読み込んで使用してください。

#### `chat_template.jinja` - ツール呼び出しの仕様
```jinja
{%- if tools is iterable and tools | length > 0 %}
    {{- "<tools>" }}
    {%- for tool in tools %}
        {{- "<function>" }}
        ...
```

**確認ポイント**:
- ツール呼び出しの形式（XML、JSON など）
- システムプロンプトの自動生成ロジック

#### `tokenizer_config.json` - トークナイザーの設定
```json
{
  "chat_template": "...",
  "eos_token": "<|im_end|>",
  "bos_token": "<|im_start|>"
}
```

### 1.3 依存関係の確認

- [ ] **テキストモデル**: `mlx-lm` のみ
- [ ] **Visionモデル**: `mlx-vlm` が必要
- [ ] **特殊なパーサー**: vLLM 専用のファイル（`*_tool_parser.py` など）がある場合、MLX 用に移植が必要

---

## 2. 設計フェーズ（Design）

### 2.1 ディレクトリ構造の作成

**各モデルに `server/` フォルダを作成**:

```
[Model-Path]/
├── config.json
├── tokenizer.json
├── model-*.safetensors
└── server/                    # ← ここを作成
    ├── apo.py                 # メインロジック
    ├── app.py                 # サーバー起動スクリプト
    └── [model]_tool_parser_mlx.py  # 必要に応じて
```

### 2.2 継承クラスの選定

- **テキストのみ**: `api_core.base.BaseMLXServer` を継承
- **画像対応**: `api_core.base.BaseMLXVisionServer` を継承

---

## 3. 実装フェーズ（Implementation）

### 3.1 `apo.py` の基本構成

```python
import os
import sys
import json

# プロジェクトルートをパスに追加
HUB_ROOT = "/Users/yamaguchinaoyuki/Desktop/PROJECT_main/mlx-model-hub"
if HUB_ROOT not in sys.path:
    sys.path.insert(0, HUB_ROOT)

from mlx_lm import load, generate
from api_core.base import BaseMLXServer

class APO(BaseMLXServer):
    """
    [モデル名] 用の API Plug-in Object
    """
    def load(self):
        import mlx.core as mx
        
        # 【ステップ1】モデルディレクトリの解決
        self.model_dir = "/path/to/model/snapshots/[commit-hash]"
        
        # 【ステップ2】モデルとトークナイザーのロード
        self.model, self.tokenizer = load(self.model_dir)
        
        # 【ステップ3】generation_config.json を読み込む
        gen_config_path = os.path.join(self.model_dir, "generation_config.json")
        if os.path.exists(gen_config_path):
            with open(gen_config_path, "r") as f:
                self.gen_config = json.load(f)
            print(f"[✓] Loaded generation_config.json: {self.gen_config}")
        else:
            # フォールバック（公式推奨値）
            self.gen_config = {
                "temperature": 0.7,
                "top_p": 0.8,
                "top_k": 20,
                "repetition_penalty": 1.05
            }
        
        # MLX 固有のパラメータを追加
        self.gen_config["max_tokens"] = 4096
        
        # 【ステップ4】デフォルトシステムプロンプト（オプション）
        self.default_system_prompt = (
            "あなたは [モデル名] です。\n\n"
            "【重要な指示】\n"
            "- 必ず日本語で応答してください。\n"
            "- 詳細で丁寧な説明を心がけてください。\n"
        )
    
    def generate(self, prompt_text: str, **kwargs) -> str:
        # 【ステップ1】ツールとシステムプロンプトの取得
        tools = kwargs.get("tools", None)
        sys_prompt = kwargs.get("system", self.default_system_prompt)
        
        # 【ステップ2】メッセージの構築
        messages = []
        if sys_prompt:
            messages.append({"role": "system", "content": sys_prompt})
        messages.append({"role": "user", "content": prompt_text})
        
        # 【ステップ3】chat_template.jinja に tools を渡す
        prompt = self.tokenizer.apply_chat_template(
            messages,
            tools=tools,  # ← 重要！
            tokenize=False,
            add_generation_prompt=True
        )
        
        # 【ステップ4】パラメータの抽出
        temp = float(kwargs.get("temperature", self.gen_config["temperature"]))
        top_p = float(kwargs.get("top_p", self.gen_config["top_p"]))
        max_tokens = int(kwargs.get("max_tokens", self.gen_config["max_tokens"]))
        
        # 【ステップ5】推論実行
        from mlx_lm.sample_utils import make_sampler
        sampler = make_sampler(temp, top_p)
        
        response = generate(
            self.model, self.tokenizer,
            prompt=prompt,
            max_tokens=max_tokens,
            sampler=sampler,
            verbose=False
        )
        
        return response
```

### 3.2 vLLM 専用ファイルの移植（必要な場合）

**例**: `qwen3coder_tool_parser.py` → `qwen3_tool_parser_mlx.py`

**移植のポイント**:
1. **vLLM の依存関係を削除**:
   ```python
   # 削除
   from vllm.entrypoints.openai.protocol import (...)
   from vllm.entrypoints.openai.tool_parsers.abstract_tool_parser import ToolParser
   ```

2. **核となるロジックのみを抽出**:
   - XML パースロジック
   - 型変換ロジック

3. **MLX で動くように書き直す**:
   ```python
   import re
   import json
   
   class Qwen3ToolParserMLX:
       def parse_tool_call(self, response: str) -> dict:
           # XMLパースロジック
           ...
   ```

### 3.3 `app.py` の作成

```python
import sys
sys.path.insert(0, "/Users/yamaguchinaoyuki/Desktop/PROJECT_main/mlx-model-hub")

from apo import APO

if __name__ == "__main__":
    server = APO(
        model_id="[モデル名]",
        port=8083  # モデルごとに異なるポート
    )
    server.run()
```

---

## 4. バージョン管理のルール

### 4.1 APO の修正・追加機能

**重要**: 常に最新版を `apo.py` にする

```bash
# 修正前
cd [Model-Path]/server/

# 現在の apo.py をバックアップ
mv apo.py apo_v1.py  # または apo_20260214.py

# 新しい apo.py を作成
# ... 修正作業 ...

# ダッシュボードからのテストは常に最新の apo.py に接続される
```

**命名規則**:
- `apo.py`: 常に最新版
- `apo_v1.py`, `apo_v2.py`: バージョン管理
- `apo_20260214.py`: 日付ベース
- `apo_default.py`: 公式実装のバックアップ

---

## 5. 検証フェーズ（Verification）

### 5.1 ダッシュボードからのテスト

```bash
# ルートディレクトリで実行
dashboard
```

**ダッシュボードの機能**:
1. モデルの一覧表示
2. サーバーの起動・停止
3. チャットテスト

### 5.2 テストチャットの送信

**重要**: テスト送信側には**ロジックを入れない**

```python
# ❌ 悪い例
response = requests.post(SERVER_URL, json={
    "prompt": transform_prompt(user_input),  # ロジックを入れている
    "temperature": calculate_temp(...)       # ロジックを入れている
})

# ✅ 良い例
response = requests.post(SERVER_URL, json={
    "prompt": "こんにちは",  # 純粋なテキスト
    "temperature": 0.7       # 固定値
})
```

**理由**: ロジックは `apo.py` に集約し、テスト側はシンプルに保つ

### 5.3 検証チェックリスト

- [ ] **起動テスト**: ダッシュボードからサーバーが起動するか
- [ ] **基本応答**: 「こんにちは」に対して適切な応答があるか
- [ ] **パラメータ反映**: `temperature` や `max_tokens` の変更が反映されるか
- [ ] **ツール呼び出し**: `tools` を渡すとツールが使われるか（該当モデルのみ）
- [ ] **長文生成**: 繰り返しループが発生しないか
- [ ] **日本語応答**: 日本語で応答するか（LoRA 適用時）

---

## 6. 重要なポイント

### 6.1 製作者の意図を反映する

**必ず読むべきファイル**:
1. `config.json` - アーキテクチャ
2. `generation_config.json` - 推奨パラメータ
3. `chat_template.jinja` - ツール呼び出しの仕様
4. `tokenizer_config.json` - トークナイザー設定

**これらを無視すると、モデルの能力を100%引き出せません。**

### 6.2 公式実装をそのまま使う

**例**: `tokenizer.apply_chat_template()` に `tools` を渡す

```python
# ❌ 悪い例：独自実装
tools_xml = self._format_tools_xml(tools)
sys_prompt += tools_xml

# ✅ 良い例：公式実装を使う
prompt = self.tokenizer.apply_chat_template(
    messages,
    tools=tools,  # ← 公式テンプレートが自動処理
    tokenize=False,
    add_generation_prompt=True
)
```

### 6.3 vLLM 専用ファイルは移植が必要

**vLLM の依存関係**:
```python
from vllm.entrypoints.openai.protocol import (...)
```

**これは MLX では動きません。** 核となるロジックのみを抽出して移植してください。

### 6.4 LoRA の適用（オプション）

```python
self.model, self.tokenizer = load(
    self.model_dir,
    adapter_path="/path/to/lora"  # LoRA アダプター
)
```

**LoRA の役割**:
- 日本語応答の強制
- 特定のタスクへの最適化

---

## 7. トラブルシューティング

### 7.1 「モジュールが見つからない」エラー

```python
# プロジェクトルートをパスに追加
HUB_ROOT = "/Users/yamaguchinaoyuki/Desktop/PROJECT_main/mlx-model-hub"
if HUB_ROOT not in sys.path:
    sys.path.insert(0, HUB_ROOT)
```

### 7.2 「ツールが使われない」

**原因**: クライアント側で `tools` を渡していない

**解決策**:
```python
response = requests.post(SERVER_URL, json={
    "prompt": "東京の天気を教えてください。",
    "tools": [...]  # ← これが必須
})
```

### 7.3 「繰り返しループが発生する」

**原因**: `repetition_penalty` が低すぎる

**解決策**:
```python
self.gen_config["repetition_penalty"] = 1.15  # 1.05 → 1.15
```

---

## 8. 完了定義

- [ ] `server/` フォルダが作成されている
- [ ] `apo.py` が `generation_config.json` を読み込んでいる
- [ ] `tokenizer.apply_chat_template()` に `tools` を渡している
- [ ] ダッシュボードからサーバーが起動できる
- [ ] テストチャットで適切な応答が得られる
- [ ] バージョン管理が適切に行われている（最新版は `apo.py`）
- [ ] `walkthrough.md` にエビデンスが記録されている
