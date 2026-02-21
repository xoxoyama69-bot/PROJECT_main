[
  
](https://github.com/nanobot-ai/nanobot)

ナノボット - MCPエージェントの構築
警告： このプロジェクトは現在開発が急ピッチで進められており、当初の設計と意図から大きく逸脱しています。大幅な変更、アーキテクチャの変更、APIの進化が予想されます。

Nanobot は、柔軟な MCP ホストを提供することで、MCP および MCP-UI を活用したエージェントの構築を可能にします。VSCode、Claude、Cursor、ChatGPT、Goose といった既存のアプリケーションにはすべて MCP ホストが含まれていますが、Nanobot はスタンドアロンのオープンソース MCP ホストとして設計されており、簡単にデプロイしたり、既存のアプリケーションに統合したりできます。Nanobot を使用すれば、MCP および MCP-UI を活用した独自のチャットボットを作成できます。

MCP ホストとは何ですか?
MCPホストは、MCPサーバーとLLM、そしてコンテキストを組み合わせ、消費者にエージェントエクスペリエンスを提供するサービスです。現在主流となっているのはチャットインターフェースですが、音声、SMS、メール、AR/VR、Slack、MCPなど、エージェントとのインタラクションに使用できるあらゆるインターフェースが利用可能です。

MCPホスト

例
以下にナノボットの実際の動作例をいくつか示します。

ブラックジャックゲーム （設定） （MCPソース）
ハグフェイスMCP （設定）
ショッピング/Shopify （設定）
インストール
Nanobot はHomebrew経由でインストールできます:

brew install nanobot-ai/tap/nanobot
nanobotこれにより、MCP ホストの実行と管理に使用できる CLI が提供されます。

はじめる
構成
Nanobot は次の 2 つの構成形式をサポートしています。

単一ファイル構成-nanobot.yamlファイル
ディレクトリベースの構成.md-エージェントファイルのあるディレクトリ
単一ファイル構成
Nanobot は次のプロバイダーをサポートしています。

OpenAI（例gpt-4）
人類学的（例claude-3）
これらを使用するには、対応する API キーを設定します。

# For OpenAI models
export OPENAI_API_KEY=sk-...

# For Anthropic models
export ANTHROPIC_API_KEY=sk-ant-...
Nanobot は指定されたモデルに基づいて正しいプロバイダーを自動的に選択します。

nanobot.yamlエージェントと MCP サーバーを定義する構成ファイル (例 ) を作成します。

例：

agents:
  dealer:
    name: Blackjack Dealer
    model: gpt-4.1
    mcpServers: blackjackmcp

mcpServers:
  blackjackmcp:
    url: https://blackjack.nanobot.ai/mcp
ナノボットを開始するには:

nanobot run ./nanobot.yaml
UI はhttp://localhost:8080で利用できます。

ディレクトリベースの構成
ファイルを使用する代わりに、各エージェントがYAML フロントマターを使用してnanobot.yaml独自のファイルで定義されるディレクトリ構造として構成を整理できます。.md

ディレクトリ構造:

my-config/
├── agents/              # Agent definitions directory
│   ├── main.md          # Main agent (auto-set as entrypoint)
│   └── helper.md        # Additional agent
└── mcp-servers.yaml     # MCP server definitions
エージェントファイル形式 ( agents/main.md):

---
name: Shopping Assistant
model: claude-3-7-sonnet-latest
mcpServers:
  - store
temperature: 0.7
---

You are a helpful shopping assistant.

Help users find products and answer their questions.
YAML フロントマターはすべてのエージェント構成フィールド (モデル、名前、mcpServers、ツール、温度など) をサポートし、マークダウン本体はエージェントの指示になります。

MCP サーバー ファイル (mcp-servers.yamlまたはmcp-servers.json):

store:
  url: https://example.com/mcp
  headers:
    Authorization: Bearer ${MY_TOKEN}
使用法：

nanobot run ./my-config/
特徴：

エージェントディレクトリ: すべてのエージェントファイルはサブディレクトリ.mdにある必要がありますagents/
自動エントリポイント:agents/main.md存在する場合は、自動的にデフォルトのエージェントとして設定されます
エージェントID :idフロントマターのフィールドを使用するか、ファイル名（なし.md）をデフォルトとして使用します。
README.md :agents/ディレクトリ内で自動的に無視されます（ドキュメント用として使用します）
完全な動作例については、directory-config の例を参照してください。

開発と貢献
貢献を歓迎します！Nanobot はまだアルファ版なので、活発な開発と急速な変更が予想されます。

ソースからビルド
make
UIの作業
Nanobot UIは./uiディレクトリ内にあります。これを使って開発するには：

古いビルド成果物を削除します。

rm -rf ./ui/dist
Nanobot バイナリを再構築します。

make
開発モードで UI を起動します。

cd ui
npm run dev
UI はポート5173から提供される必要があります。Nanobot
はポート8080で実行され、UI リクエストを に転送します:5173。

機能とロードマップ
Nanobot は、完全準拠の MCP ホストとなり、すべての MCP + MCP-UI 機能をサポートすることを目指しています。

特集カテゴリー	特徴	状態
MCPコア	やるべきこと	✅ 実装済み
やるべきこと	🚧 部分的
やるべきこと	❌ まだ
やるべきこと	✅ 実装済み
MCP-UI	やるべきこと	🚧 部分的
やるべきこと	✅ 実装済み
やるべきこと	❌ まだ
✅ = 実装済み 🚧 = 一部 / 進行中 ❌ = まだ ⏳ = 計画中

ロードマップ
完全なMCP + MCP-UI準拠
より堅牢なマルチエージェントサポート
本番環境対応のUI
モデルプロバイダーのサポートの拡張
拡張された認証およびセキュリティ機能
フロントエンド統合（Slack、SMS、メール、埋め込みウェブエージェント）
既存のアプリやウェブサイトへの簡単な埋め込み
ライセンス
Nanobot はApache 2.0 Licenseに基づいてライセンスされます。

リンク
ウェブサイト: nanobot.ai
GitHub: github.com/nanobot-ai/nanobot

https://github.com/AMAP-ML/Code2World
Code2World: レンダリング可能なコード生成による GUI ワールド モデル
   

📖 TL;DR: GUI ワールド モデルとして次の状態レンダリングを備えたコーダー。

🎯 概要
自律型GUIエージェントは、インターフェースを認識してアクションを実行することで、環境と対話します。仮想サンドボックスとして、GUIワールドモデルは、アクション条件付き予測を可能にすることで、エージェントに人間のような先見の明を与えます。しかし、既存のテキストベースおよびピクセルベースのアプローチでは、高い視覚的忠実度ときめ細かい構造制御性を同時に実現するのが困難です。この目的のために、レンダリング可能なコード生成を介して次の視覚状態をシミュレートするビジョン言語コーダーであるCode2Worldを提案します。特に、データ不足の問題に対処するために、GUIの軌跡を高忠実度のHTMLに変換し、視覚フィードバック修正ループを通じて合成コードを改良することでAndroidCodeを構築し、 8万を超える高品質の画面アクションペアを生み出しました。既存のVLMをコード予測に適応させるために、まずフォーマットレイアウトの追従のためにコールドスタートとしてSFTを実行し、次に視覚的なセマンティック忠実度とアクションの一貫性を強化することで最終的なレンダリング結果を使用するレンダリング対応強化学習をさらに適用します。広範囲にわたる実験の結果、Code2World-8BはGPT-5やGemini-3-Pro-Imageといった競合に匹敵する、最高性能の次UI予測を実現することが実証されました。特にCode2Worldは柔軟な方法で下流ナビゲーションの成功率を大幅に向上させ、AndroidWorldナビゲーションにおいてGemini-2.5-Flashの成功率を9.5%向上させました。

ティーザー 図1. Code2Worldの図解。現在のGUIの観察とアクションが与えられると、Code2Worldはレンダリング可能なコード生成を通じて次のスクリーンショットを予測します。

🕹️ 使用方法
環境設定
クリーンな Python 環境を設定することをお勧めします。
conda create -n c2w python=3.10 -y
conda activate c2w
cd Code2World
pip install -r requirements.txt
Android World の構成を参考に、Android エミュレータ環境を設定します。
環境変数で OPENAI_API_KEY を設定します。
Hugging Face から事前トレーニング済みの Code2World の重みをダウンロードし、android_world/agents/m3a_qwen.py の 38 行目にパスを設定します。
model_name="ckpt/Code2World"
GUIエージェントの強化にはCode2Worldを使用する
AndroidWorld をテストするには、次のコマンドを実行します。

python -u run.py --agent_name='m3a_gemini25f_Code2World'  --console_port=5556 --grpc_port=8554  --checkpoint_dir='ckpt/m3a_gemini25f_Code2World' 
🏅 実験
表1.同一デバイス上での基本機能を評価するAndroid Control (ID)と、未知のデバイスや複数アプリのシナリオにおける汎用性の堅牢性をテストするGUI Odyssey (OOD)における、様々な画像およびコード生成モデルの定量的比較。最高スコアは太字で、次点は下線部。 タブ1

📌 例
Code2Worldと3つのベースラインにおける、次世代GUI状態生成のより定性的な比較を以下に示します。 図2. ホーム画面からメールアプリを起動して受信トレイにアクセスします。図3. Cerebra Researchアプリで「すべてのニュース」ボタンをクリックしてニュースコンテンツを表示します。図4. リマインダーアプリで「完了」ボタンをタップして、リマインダータスクを完了としてマークします。図5. eコマースアプリで「フィルターを適用」ボタンをタップして商品リストを更新し、商品フィルターを適用します。ケース1 ケース2
ケース3 ケース4

📑 引用
私たちのプロジェクトが役に立つと思われる場合は、リポジトリにスターを付けて、次のように私たちの論文を引用していただければ幸いです。

@article{zheng2026code2world,
  title={Code2World: A GUI World Model via Renderable Code Generation},
  author={Zheng, Yuhao and Zhong, Li'an and Wang, Yi and Dai, Rui and Liu, Kaikui and Chu, Xiangxiang and Lv, Linyuan and Torr, Philip and Lin, Kevin Qinghong},
  journal={arXiv preprint arXiv:2602.09856},
  year={2026}
}

https://github.com/AndyMik90/Auto-Claude
オートクロード
ソフトウェアを計画、構築、検証する自律型マルチエージェント コーディング フレームワーク。

オートクロードカンバンボード

ライセンス 不和 ユーチューブ CI 素晴らしいクロード・コードで言及

ダウンロード
安定版リリース
安定した

プラットフォーム	ダウンロード
ウィンドウズ	オートクロード-2.7.5-win32-x64.exe
macOS（Apple Silicon）	オートクロード-2.7.5-ダーウィン-arm64.dmg
macOS（インテル）	オートクロード-2.7.5-ダーウィン-x64.dmg
リナックス	自動クロード-2.7.5-linux-x86_64.AppImage
Linux（Debian）	Auto-Claude-2.7.5-linux-amd64.deb
Linux (フラットパック)	オートクロード-2.7.5-linux-x86_64.flatpak
ベータ版リリース
⚠️ベータ版にはバグや重大な変更が含まれている可能性があります。すべてのリリースを表示

ベータ

プラットフォーム	ダウンロード
ウィンドウズ	オートクロード-2.7.6-beta.6-win32-x64.exe
macOS（Apple Silicon）	オートクロード-2.7.6-beta.6-darwin-arm64.dmg
macOS（インテル）	オートクロード-2.7.6-beta.6-darwin-x64.dmg
リナックス	オートクロード-2.7.6-beta.6-linux-x86_64.AppImage
Linux（Debian）	Auto-Claude-2.7.6-beta.6-linux-amd64.deb
Linux (フラットパック)	オートクロード-2.7.6-beta.6-linux-x86_64.flatpak
すべてのリリースには、セキュリティ検証のための SHA256 チェックサムと VirusTotal スキャン結果が含まれています。

要件
Claude Pro/Max サブスクリプション-こちらから入手
クロード・コード CLI -npm install -g @anthropic-ai/claude-code
Gitリポジトリ- プロジェクトはGitリポジトリとして初期化する必要があります
クイックスタート
お使いのプラットフォーム用のアプリをダウンロードしてインストールします
プロジェクトを開く- Gitリポジトリフォルダを選択する
Connect Claude - アプリがOAuthの設定をガイドします
タスクを作成する- 何を構築したいか説明してください
動作を見る- エージェントが自律的に計画、コーディング、検証します
特徴
特徴	説明
自律タスク	目標を説明してください。エージェントが計画、実装、検証を担当します。
並列実行	最大12のエージェント端末で複数のビルドを同時に実行
分離されたワークスペース	すべての変更はgitワークツリーで行われるため、メインブランチは安全に保たれます
自己検証QA	品質保証ループが組み込まれており、レビュー前に問題を検出します
AIを活用したマージ	メインに統合する際の自動競合解決
メモリ層	エージェントはセッション全体にわたって洞察を維持し、よりスマートなビルドを実現します
GitHub/GitLab 統合	問題をインポートし、AIで調査し、マージリクエストを作成します
線形積分	チームの進捗状況を追跡するためにタスクをLinearと同期する
クロスプラットフォーム	Windows、macOS、Linux 向けのネイティブ デスクトップ アプリ
自動更新	新しいバージョンがリリースされると、アプリは自動的に更新されます
インタフェース
カンバンボード
計画から完了まで、視覚的なタスク管理。タスクを作成し、エージェントの進捗状況をリアルタイムで監視します。

エージェント端末
ワンクリックでタスクコンテキストを注入できるAI搭載ターミナル。複数のエージェントを起動して並列処理を実現します。

エージェント端末

ロードマップ
競合他社の分析とオーディエンスターゲティングを備えた AI 支援機能計画。

ロードマップ

追加機能
Insights - コードベースを探索するためのチャットインターフェース
アイデア創出- 改善点、パフォーマンスの問題、脆弱性を発見
変更ログ- 完了したタスクからリリースノートを生成する
プロジェクト構造
Auto-Claude/
├── apps/
│   ├── backend/     # Python agents, specs, QA pipeline
│   └── frontend/    # Electron desktop application
├── guides/          # Additional documentation
├── tests/           # Test suite
└── scripts/         # Build utilities
CLI の使用法
ヘッドレス操作、CI/CD 統合、またはターミナルのみのワークフローの場合:

cd apps/backend

# Create a spec interactively
python spec_runner.py --interactive

# Run autonomous build
python run.py --spec 001

# Review and merge
python run.py --spec 001 --review
python run.py --spec 001 --merge
完全な CLI ドキュメントについては、guides/CLI-USAGE.mdを参照してください。

発達
ソースからビルドしたり貢献したりしたいですか?開発セットアップの詳細な手順については、CONTRIBUTING.mdをご覧ください。

Linux 固有のビルド (Flatpak、AppImage) については、guides/linux.mdを参照してください。

安全
Auto Claude は 3 層のセキュリティ モデルを使用します。

OS サンドボックス- Bash コマンドは分離して実行されます
ファイルシステムの制限- 操作はプロジェクトディレクトリに制限されます
動的コマンド許可リスト- 検出されたプロジェクトスタックに基づいて承認されたコマンドのみ
すべてのリリースは次のとおりです。

公開前にVirusTotalでスキャン済み
検証のためにSHA256チェックサムを含める
該当する場合はコード署名されています（macOS）
利用可能なスクリプト
指示	説明
npm run install:all	バックエンドとフロントエンドの依存関係をインストールする
npm start	デスクトップアプリをビルドして実行する
npm run dev	ホットリロードで開発モードで実行
npm run package	現在のプラットフォーム用のパッケージ
npm run package:mac	macOS用パッケージ
npm run package:win	Windows用パッケージ
npm run package:linux	Linux用パッケージ
npm run package:flatpak	Flatpak としてパッケージ化 ( guides/linux.mdを参照)
npm run lint	リンターを実行する
npm test	フロントエンドテストを実行する
npm run test:backend	バックエンドテストを実行する
貢献
貢献を歓迎します！CONTRIBUTING.mdをご覧ください。

開発セットアップ手順
コードスタイルガイドライン
テスト要件
プルリクエストプロセス
コミュニティ
Discord -コミュニティに参加する
問題-バグを報告したり、機能をリクエストしたりする
ディスカッション-質問する
ライセンス
AGPL-3.0 - GNU Affero 一般公衆利用許諾書 v3.0

Auto Claudeは無料でご利用いただけます。改変・配布する場合、またはサービスとして実行する場合は、コードもAGPL-3.0に基づくオープンソースである必要があります。

クローズドソースの使用ケースでは商用ライセンスが利用可能です。

スターの歴史

https://github.com/rowboatlabs/rowboat

手漕ぎボート
作業を知識グラフに変換し、それに基づいて行動するオープンソースの AI 同僚

Rowboat は、電子メールや会議メモに接続し、長期にわたるナレッジ グラフを構築し、そのコンテキストを使用して、自分のマシン上でプライベートに作業を完了できるようにします。

次のようなことが可能です。

Build me a deck about our next quarter roadmap→ ナレッジグラフのコンテキストを使用してPDFを生成します
Prep me for my meeting with Alex→ 過去の決定、未解決の質問、関連するスレッドを簡潔な概要（または音声メモ）にまとめます
いつでもナレッジグラフを視覚化、編集、更新できます（Markdown のみ）
音声メモを録音して、グラフ内の重要なポイントを自動的にキャプチャして更新します。
Mac/Windows/Linux用の最新版をダウンロード:ダウンロード

デモ
デモ

動画全編を見る

インストール
Mac/Windows/Linux用の最新版をダウンロード: ダウンロード

すべてのリリースファイル: https://github.com/rowboatlabs/rowboat/releases/latest

Googleの設定
Google サービス (Gmail、カレンダー、ドライブ) を接続するには、Google セットアップに従ってください。

音声メモ
音声メモを有効にするには (オプション)、~/.rowboat/config/deepgram.json に Deepgram API キーを追加します。

{
  "apiKey": "<key>"
}
ウェブ検索
Brave ウェブ検索 (オプション) を使用するには、~/.rowboat/config/brave-search.json に Brave API キーを追加します。

Exa リサーチ検索 (オプション) を使用するには、~/.rowboat/config/exa-search.json に Exa API キーを追加します。

（上記と同じ形式）

何をするのか
Rowboat は、次のことができるローカルファーストの AI 同僚です。

再度説明したくない重要なコンテキスト（人、プロジェクト、決定、コミットメント）を覚えておいてください
今何が重要かを理解する（会議の前、メールに返信しているとき、ドキュメントを書いているとき）
実際の成果物（概要、メール、ドキュメント、PDF スライド）の作成、要約、計画、制作を通じて、行動を支援します。
内部的には、Rowboat は、バックリンク付きのプレーンな Markdown ノートのObsidian 互換のボールトを維持しています。これは、検査および編集できる透明な「作業メモリ」です。

統合
Rowboat は、次のような、すでに実行した作業からメモリを構築します。

Gmail（メール）
グラノーラ（会議メモ）
ホタル（会議メモ）
どう違うのか
ほとんどの AI ツールは、トランスクリプトまたはドキュメントを検索して、オンデマンドでコンテキストを再構築します。

代わりに、 Rowboat は長期にわたる知識を維持します。

文脈は時間の経過とともに蓄積される
関係は明示的かつ検査可能である
ノートはモデル内に隠されておらず、編集可能です
すべてがあなたのマシン上にプレーンなMarkdownとして保存されます
その結果、毎回いきなり思い出すのではなく、蓄積されていく記憶が生まれます。

何ができるか
事前の決定、スレッド、未解決の質問からの会議の準備
歴史と約束に基づいたメール作成
進行中のコンテキストから生成されたドキュメントとデッキ（PDF スライドを含む）
フォローアップ: 決定事項、アクション項目、および担当者を記録して、何も見落とされないようにします。
マシン上のヘルプ: ファイルを作成し、メモにまとめ、ローカル ツールを使用してワークフローを実行します (明示的でレビュー可能なアクションを使用)
バックグラウンドエージェント
Rowboat は、バックグラウンド エージェントを起動して繰り返し作業を自動的に実行できるため、毎回尋ねなくても日常的なタスクが実行されます。

例:

バックグラウンドでメールの返信の下書きを作成する（過去の状況や約束に基づいて）
毎朝毎日の音声メモを生成する（議題、優先事項、今後の会議）
最新のメールやメモから定期的なプロジェクト更新情報を作成する
新しい情報が入ってきたら、ナレッジグラフを最新の状態に保ちましょう
実行する内容、実行するタイミング、ローカルの Markdown ボールトに書き戻す内容を制御します。

自分のモデルを持参する
Rowboat は、好みのモデル設定で動作します。

OllamaまたはLM Studio経由のローカルモデル
ホストされたモデル（独自の API キー/プロバイダーを用意）
いつでもモデルを交換できます。データはローカルのMarkdownボールトに保存されます。
ツールを使ってボートを拡張する（MCP）
Rowboatは、 Model Context Protocol（MCP）を介して外部ツールやサービスに接続できます。つまり、検索、データベース、CRM、サポートツール、自動化ツール、あるいは独自の社内ツールなどをプラグインとして接続できるということです。

例: Exa (Web 検索)、Twitter/X、ElevenLabs (音声)、Slack、Linear/Jira、GitHub など。

地域重視の設計
すべてのデータはプレーンなMarkdownとしてローカルに保存されます
独自のフォーマットやホストのロックインはありません
いつでもすべてを検査、編集、バックアップ、削除できます

https://github.com/google/
言語抽出
PyPIバージョン GitHubスター テスト 掲載日

目次
導入
LangExtract を選ぶ理由
クイックスタート
インストール
クラウドモデルの API キーの設定
カスタムモデルプロバイダーの追加
OpenAIモデルの使用
OllamaでローカルLLMを使用する
その他の例
ロミオとジュリエット全文抽出
薬剤抽出
放射線レポートの構造化：RadExtract
コミュニティプロバイダー
貢献
テスト
免責事項
導入
LangExtractは、LLMを用いてユーザー定義の指示に基づき、非構造化テキスト文書から構造化情報を抽出するPythonライブラリです。臨床記録や報告書などの資料を処理し、抽出されたデータがソーステキストと一致することを確認しながら、重要な詳細を識別・整理します。

LangExtract を選ぶ理由
正確なソース グラウンディング:すべての抽出をソース テキスト内の正確な位置にマッピングし、視覚的な強調表示を可能にして、追跡と検証を容易にします。
信頼性の高い構造化出力:少数のショットの例に基づいて一貫した出力スキーマを適用し、Gemini などのサポートされているモデルで制御された生成を活用して、堅牢で構造化された結果を保証します。
長いドキュメント向けに最適化:テキスト チャンク、並列処理、および複数のパスによるより高い再現率を実現する最適化された戦略を使用して、大規模なドキュメント抽出の「干し草の山から針を探す」課題を克服します。
インタラクティブな視覚化:自己完結型のインタラクティブな HTML ファイルを即座に生成し、抽出された数千のエンティティを元のコンテキストで視覚化して確認します。
柔軟な LLM サポート: Google Gemini ファミリーなどのクラウドベースの LLM から、組み込みの Ollama インターフェースを介したローカルのオープンソース モデルまで、好みのモデルをサポートします。
あらゆるドメインに適応可能：わずか数例から、あらゆるドメインの抽出タスクを定義できます。LangExtractは、モデルの微調整を必要とせずに、お客様のニーズに合わせて適応します。
LLMの世界知識を活用する：正確なプロンプトの文言と少数の事例を用いて、抽出タスクにおけるLLMの知識の活用方法に影響を与えます。推論された情報の正確性とタスク仕様への準拠は、選択されたLLM、タスクの複雑さ、プロンプトの指示の明確さ、およびプロンプトの事例の性質に依存します。
クイックスタート
注: Geminiのようなクラウドホスト型モデルを使用するにはAPIキーが必要です。キーの取得と設定方法については、APIキーの設定セクションをご覧ください。

わずか数行のコードで構造化された情報を抽出します。

1. 抽出タスクを定義する
まず、抽出したい内容を明確に説明するプロンプトを作成します。次に、モデルをガイドするための高品質な例を提供します。

import langextract as lx
import textwrap

# 1. Define the prompt and extraction rules
prompt = textwrap.dedent("""\
    Extract characters, emotions, and relationships in order of appearance.
    Use exact text for extractions. Do not paraphrase or overlap entities.
    Provide meaningful attributes for each entity to add context.""")

# 2. Provide a high-quality example to guide the model
examples = [
    lx.data.ExampleData(
        text="ROMEO. But soft! What light through yonder window breaks? It is the east, and Juliet is the sun.",
        extractions=[
            lx.data.Extraction(
                extraction_class="character",
                extraction_text="ROMEO",
                attributes={"emotional_state": "wonder"}
            ),
            lx.data.Extraction(
                extraction_class="emotion",
                extraction_text="But soft!",
                attributes={"feeling": "gentle awe"}
            ),
            lx.data.Extraction(
                extraction_class="relationship",
                extraction_text="Juliet is the sun",
                attributes={"type": "metaphor"}
            ),
        ]
    )
]
注:例はモデルの動作を制御します。各例は、extraction_text理想的には例の内容を逐語的にtext（言い換えなしで）記述し、出現順に並べる必要があります。Prompt alignment例がこのパターンに従わない場合、LangExtract はデフォルトで警告を発します。最良の結果を得るには、これらの問題を解決してください。

2. 抽出を実行する
入力テキストとプロンプト資料をlx.extract関数に提供します。

# The input text to be processed
input_text = "Lady Juliet gazed longingly at the stars, her heart aching for Romeo"

# Run the extraction
result = lx.extract(
    text_or_documents=input_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemini-2.5-flash",
)
モデル選択：gemini-2.5-flash速度、コスト、品質のバランスに優れた、推奨されるデフォルトです。より深い推論を必要とする非常に複雑なタスクでは、gemini-2.5-proより優れた結果が得られる可能性があります。大規模環境または本番環境での使用には、スループットを向上させ、レート制限を回避するために、Tier 2 Gemini クォータの使用をお勧めします。詳細については、レート制限に関するドキュメントをご覧ください。

モデルのライフサイクル：Gemini モデルにはライフサイクルがあり、廃止日が定められています。最新の安定バージョンとレガシーバージョンに関する情報を入手するには、公式のモデルバージョンドキュメントを参照してください。

3. 結果を視覚化する
抽出結果はファイルに保存できます.jsonl。これは言語モデルデータの処理によく使用される形式です。LangExtract はこのファイルからインタラクティブな HTML ビジュアライゼーションを生成し、文脈内でエンティティを確認できます。

# Save the results to a JSONL file
lx.io.save_annotated_documents([result], output_name="extraction_results.jsonl", output_dir=".")

# Generate the visualization from the file
html_content = lx.visualize("extraction_results.jsonl")
with open("visualization.html", "w") as f:
    if hasattr(html_content, 'data'):
        f.write(html_content.data)  # For Jupyter/Colab
    else:
        f.write(html_content)
これにより、アニメーション化されたインタラクティブな HTML ファイルが作成されます。

ロミオとジュリエットの基本的な視覚化

LLM知識の活用に関する注記：この例では、テキストの証拠に忠実な抽出を示しています。例えば、Lady Julietの感情状態から「longing」を抽出し、「gazed longingly at the stars」から「earning」を識別しています。このタスクは、LLMの世界知識をより多く活用した属性を生成するように修正できます（例：またはを追加する"identity": "Capulet family daughter"）"literary_context": "tragic heroine"。テキストの証拠と知識推論のバランスは、プロンプトの指示と例の属性によって制御されます。

長い文書へのスケーリング
大きなテキストの場合は、並列処理と強化された感度を使用して、URL からドキュメント全体を直接処理できます。

# Process Romeo & Juliet directly from Project Gutenberg
result = lx.extract(
    text_or_documents="https://www.gutenberg.org/files/1513/1513-0.txt",
    prompt_description=prompt,
    examples=examples,
    model_id="gemini-2.5-flash",
    extraction_passes=3,    # Improves recall through multiple passes
    max_workers=20,         # Parallel processing for speed
    max_char_buffer=1000    # Smaller contexts for better accuracy
)
このアプローチは、高い精度を維持しながら、小説全体から数百のエンティティを抽出できます。インタラクティブな視覚化により、大規模な結果セットをシームレスに処理できるため、出力されたJSONLファイルから数百のエンティティを容易に探索できます。詳細な結果とパフォーマンスの分析については、ロミオとジュリエットの抽出例をご覧ください→。

Vertex AI バッチ処理
Vertex AI Batch API を有効にして、大規模なタスクのコストを節約しますlanguage_model_params={"vertexai": True, "batch": {"enabled": True}}。

この例では、Vertex AI Batch API の使用例を参照してください。

インストール
PyPIから
pip install langextract
ほとんどのユーザーに推奨されます。隔離された環境では、仮想環境の使用を検討してください。

python -m venv langextract_env
source langextract_env/bin/activate  # On Windows: langextract_env\Scripts\activate
pip install langextract
ソースから
pyproject.tomlLangExtract は依存関係の管理に最新の Python パッケージを使用します。

をインストールすると-eパッケージが開発モードになり、再インストールせずにコードを変更できるようになります。

git clone https://github.com/google/langextract.git
cd langextract

# For basic installation:
pip install -e .

# For development (includes linting tools):
pip install -e ".[dev]"

# For testing (includes pytest):
pip install -e ".[test]"
ドッカー
docker build -t langextract .
docker run --rm -e LANGEXTRACT_API_KEY="your-api-key" langextract python your_script.py
クラウドモデルの API キーの設定
LangExtractをクラウドホスト型モデル（GeminiやOpenAIなど）で使用する場合は、APIキーを設定する必要があります。デバイス上のモデルではAPIキーは不要です。ローカルLLMを使用する開発者向けに、LangExtractはOllamaの組み込みサポートを提供しており、推論エンドポイントを更新することで他のサードパーティAPIにも拡張できます。

APIキーソース
API キーの取得元:

Gemini モデル用のAI Studio
エンタープライズ向けVertex AI
OpenAI モデル用のOpenAI プラットフォーム
環境でAPIキーを設定する
オプション1: 環境変数

export LANGEXTRACT_API_KEY="your-api-key-here"
オプション 2: .env ファイル (推奨)

API キーを.envファイルに追加します。

# Add API key to .env file
cat >> .env << 'EOF'
LANGEXTRACT_API_KEY=your-api-key-here
EOF

# Keep your API key secure
echo '.env' >> .gitignore
Python コード内:

import langextract as lx

result = lx.extract(
    text_or_documents=input_text,
    prompt_description="Extract information...",
    examples=[...],
    model_id="gemini-2.5-flash"
)
オプション 3: 直接 API キー (本番環境では推奨されません)

コード内で API キーを直接指定することもできますが、本番環境での使用には推奨されません。

result = lx.extract(
    text_or_documents=input_text,
    prompt_description="Extract information...",
    examples=[...],
    model_id="gemini-2.5-flash",
    api_key="your-api-key-here"  # Only use this for testing/development
)
オプション 4: Vertex AI (サービス アカウント)

サービス アカウントによる認証にはVertex AIを使用します。

result = lx.extract(
    text_or_documents=input_text,
    prompt_description="Extract information...",
    examples=[...],
    model_id="gemini-2.5-flash",
    language_model_params={
        "vertexai": True,
        "project": "your-project-id",
        "location": "global"  # or regional endpoint
    }
)
カスタムモデルプロバイダーの追加
LangExtractは、軽量プラグインシステムを介してカスタムLLMプロバイダーをサポートします。コアコードを変更することなく、新しいモデルのサポートを追加できます。

コアライブラリとは独立して新しいモデルのサポートを追加する
プロバイダを別のPythonパッケージとして配布する
カスタム依存関係を分離しておく
優先度ベースの解決により組み込みプロバイダーをオーバーライドまたは拡張する
以下の方法については、プロバイダー システム ドキュメントの詳細なガイドを参照してください。

プロバイダーを登録する@registry.register(...)
発見のためのエントリーポイントを公開する
get_schema_class()オプションで構造化された出力のためのスキーマを提供する
工場との統合create_model(...)
OpenAIモデルの使用
LangExtract は OpenAI モデルをサポートしています (オプションの依存関係が必要です: pip install langextract[openai])。

import langextract as lx

result = lx.extract(
    text_or_documents=input_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gpt-4o",  # Automatically selects OpenAI provider
    api_key=os.environ.get('OPENAI_API_KEY'),
    fence_output=True,
    use_schema_constraints=False
)
注: LangExtract はまだ OpenAI のスキーマ制約を実装していないため、 OpenAI モデルにはfence_output=Trueとが必要です。use_schema_constraints=False

OllamaでローカルLLMを使用する
LangExtract は Ollama を使用したローカル推論をサポートしており、API キーなしでモデルを実行できます。

import langextract as lx

result = lx.extract(
    text_or_documents=input_text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemma2:2b",  # Automatically selects Ollama provider
    model_url="http://localhost:11434",
    fence_output=False,
    use_schema_constraints=False
)
クイック セットアップ: ollama.comから Ollama をインストールし、 を実行してollama pull gemma2:2bからを実行しますollama serve。

詳細なインストール、Docker のセットアップ、および例については、 を参照してくださいexamples/ollama/。

その他の例
LangExtract の動作の追加例:

ロミオとジュリエット全文抽出
LangExtractは、URLから直接ドキュメント全体を処理できます。この例では、プロジェクト・グーテンベルクの『ロミオとジュリエット』全文（147,843文字）からの抽出を示し、並列処理、順次抽出パス、そして長いドキュメント処理におけるパフォーマンス最適化を示します。

ロミオとジュリエットの全文例を見る→

薬剤抽出
免責事項：このデモは、LangExtract の基本的な機能を説明することのみを目的としています。完成品または承認済みの製品を示すものではなく、いかなる疾患または症状の診断または治療の提案を意図したものではなく、医学的アドバイスとして使用しないでください。

LangExtractは、臨床テキストから構造化された医療情報を抽出することに優れています。これらの例は、基本的なエンティティ認識（薬剤名、投与量、投与経路）と関係抽出（薬剤とその属性の関連付け）の両方を示しており、LangExtractが医療アプリケーションに有効であることを示しています。

薬剤例を見る →

放射線レポートの構造化：RadExtract
HuggingFace Spaces のライブインタラクティブデモ「RadExtract」では、LangExtract が放射線科レポートを自動構築する様子をご覧いただけます。セットアップは不要で、ブラウザで直接お試しいただけます。

RadExtractデモを見る→

コミュニティプロバイダー
カスタムモデルプロバイダーでLangExtractを拡張しましょう！コミュニティプロバイダープラグインレジストリをチェックして、コミュニティによって作成されたプロバイダーを見つけたり、独自のプロバイダーを追加したりしてください。

プロバイダー プラグインを作成する詳細な手順については、「カスタム プロバイダー プラグインの例」を参照してください。

貢献
貢献を歓迎します！開発、テスト、プルリクエストを開始するには、 CONTRIBUTING.mdをご覧ください。パッチを提出する前に、貢献者ライセンス契約に署名する必要があります 。

テスト
ソースからローカルでテストを実行するには:

# Clone the repository
git clone https://github.com/google/langextract.git
cd langextract

# Install with test dependencies
pip install -e ".[test]"

# Run all tests
pytest tests
あるいは、tox を使用して完全な CI マトリックスをローカルで再現します。

tox  # runs pylint + pytest on Python 3.10 and 3.11
Ollama 統合テスト
Ollama をローカルにインストールしている場合は、統合テストを実行できます。

# Test Ollama integration (requires Ollama running with gemma2:2b model)
tox -e ollama-integration
このテストは、Ollama が利用可能かどうかを自動的に検出し、実際の推論テストを実行します。

発達
コードのフォーマット
このプロジェクトでは、一貫したコード スタイルを維持するために自動フォーマット ツールを使用します。

# Auto-format all code
./autoformat.sh

# Or run formatters separately
isort langextract tests --profile google --line-length 80
pyink langextract tests --config pyproject.toml
コミット前フック
自動書式チェックの場合:

pre-commit install  # One-time setup
pre-commit run --all-files  # Manual run
リンティング
PR を送信する前に linting を実行します。

pylint --rcfile=.pylintrc langextract tests
完全な開発ガイドラインについては、CONTRIBUTING.md を参照してください。

免責事項
これはGoogleが公式にサポートしている製品ではありません。LangExtractを本番環境や出版物で使用する場合は、適切な引用と使用の承認をお願いいたします。使用はApache 2.0ライセンスの対象となります。健康関連アプリケーションの場合、LangExtractの使用は Health AI Developer Foundations利用規約にも従う必要があります。


https://github.com/obra/superpowers
超能力
Superpowers は、コーディング エージェント用の完全なソフトウェア開発ワークフローであり、構成可能な一連の「スキル」と、エージェントがそれらを確実に使用できるようにするいくつかの初期指示に基づいて構築されています。

仕組み
それはコーディングエージェントを起動した瞬間から始まります。あなたが何かを構築しようとしているのを認識すると、エージェントはただコードを書こうとするのではなく、一歩下がって、あなたが本当に何をしようとしているのかを尋ねます。

会話から仕様が抽出されると、実際に読んで理解できるほど短い断片でそれが表示されます。

設計を承認した後、エージェントは、センスがなく、判断力がなく、プロジェクトの文脈も理解できず、テストを嫌う熱心なジュニアエンジニアでも理解できる、明確な実装計画を作成します。この計画では、真のレッド/グリーンTDD、YAGNI（You Aren't Gonna Need It）、そしてDRYを重視しています。

次に、「開始」ボタンを押すと、サブエージェント駆動開発プロセスが開始され、エージェントが各エンジニアリングタスクを実行し、作業内容を検査・レビューしながら作業を進めていきます。クロードが、あなたが立てた計画から逸脱することなく、一度に数時間自律的に作業できることは珍しくありません。

他にもたくさんの機能がありますが、これがシステムの核心です。スキルは自動的に発動するので、特別な操作は必要ありません。コーディングエージェントはまさにスーパーパワーを持っているのです。

スポンサーシップ
Superpowers が、あなたにとって収益につながる活動に役立ち、その気があるなら、私のオープンソース活動へのスポンサーを検討していただければ幸いです。

ありがとう！

ジェシー
インストール
注:インストール方法はプラットフォームによって異なります。Claude Code または Cursor にはプラグインマーケットプレイスが組み込まれています。Codex と OpenCode は手動でセットアップする必要があります。

Claude Code（プラグインマーケットプレイス経由）
Claude Code で、まずマーケットプレイスを登録します。

/plugin marketplace add obra/superpowers-marketplace
次に、このマーケットプレイスからプラグインをインストールします。

/plugin install superpowers@superpowers-marketplace
カーソル（プラグインマーケットプレイス経由）
Cursor Agent チャットで、マーケットプレイスからインストールします。

/plugin-add superpowers
コーデックス
Codex に伝える:

Fetch and follow instructions from https://raw.githubusercontent.com/obra/superpowers/refs/heads/main/.codex/INSTALL.md
詳細なドキュメント: docs/README.codex.md

オープンコード
OpenCode に伝える:

Fetch and follow instructions from https://raw.githubusercontent.com/obra/superpowers/refs/heads/main/.opencode/INSTALL.md
詳細なドキュメント: docs/README.opencode.md

インストールの確認
選択したプラットフォームで新しいセッションを開始し、スキルをトリガーする操作（例えば、「この機能の計画を手伝ってほしい」や「この問題をデバッグしたい」など）を要求します。エージェントは関連するスーパーパワースキルを自動的に起動します。

基本的なワークフロー
ブレインストーミング- コードを書く前に行います。質問を通して大まかなアイデアを洗練させ、代替案を検討し、検証のために設計をセクションごとに提示します。設計書を保存します。

using-git-worktrees - 設計承認後に有効化します。新しいブランチに分離されたワークスペースを作成し、プロジェクトのセットアップを実行し、クリーンなテストベースラインを検証します。

writing-plans - 承認されたデザインで起動します。作業を2～5分程度の短いタスクに分割します。各タスクには正確なファイルパス、完全なコード、検証手順が記載されています。

サブエージェント駆動開発または実行計画- 計画に基づいて起動します。タスクごとに新しいサブエージェントをディスパッチし、2段階レビュー（仕様準拠、コード品質）を実施するか、人間によるチェックポイントを設けてバッチ処理で実行します。

テスト駆動開発- 実装時に有効です。RED-GREEN-REFACTOR（失敗するテストを書き、失敗を確認し、最小限のコードを書き、成功することを確認し、コミットする）を強制します。テスト前に書かれたコードは削除します。

requesting-code-review - タスク間の合間にアクティブ化します。計画に照らし合わせてレビューを行い、重大度別に問題を報告します。重大な問題は進捗を妨げます。

finishing-a-development-branch - タスクが完了すると起動します。テストを検証し、オプション（マージ/PR/保持/破棄）を提示し、ワークツリーをクリーンアップします。

エージェントはタスクを実行する前に関連スキルを確認します。ワークフローは提案ではなく、必須です。

中身
スキルライブラリ
テスト

テスト駆動開発- RED-GREEN-REFACTOR サイクル (テストのアンチパターンの参照を含む)
デバッグ

体系的デバッグ- 4 段階の根本原因プロセス (根本原因追跡、多層防御、条件ベース待機手法を含む)
完了前の検証- 実際に修正されていることを確認する
コラボレーション

ブレインストーミング- ソクラテス式デザインの洗練
writing-plans - 詳細な実施計画
実行計画- チェックポイント付きのバッチ実行
dispatching-parallel-agents - 同時サブエージェントワークフロー
コードレビューの依頼- レビュー前チェックリスト
コードレビューの受信- フィードバックへの対応
using-git-worktrees - 並列開発ブランチ
開発ブランチの完了- マージ/PR 決定ワークフロー
サブエージェント駆動開発- 2 段階レビュー (仕様準拠、次にコード品質) による高速反復
メタ

ライティングスキル- ベストプラクティスに従って新しいスキルを作成する（テスト方法論を含む）
スーパーパワーの使用- スキルシステムの紹介
哲学
テスト駆動開発- 常に最初にテストを書く
アドホックよりも体系的、推測よりもプロセス
複雑さの軽減- シンプルさを第一目標とする
主張よりも証拠- 成功を宣言する前に検証する
続きを読む:クロード・コードのスーパーパワー

貢献
スキルはこのリポジトリに直接保存されています。貢献するには：

リポジトリをフォークする
スキルのブランチを作成する
writing-skills新しいスキルの作成とテストについては、スキルをフォローしてください
PRを送信する
skills/writing-skills/SKILL.md完全なガイドについては、こちらをご覧ください。

更新中
プラグインを更新すると、スキルは自動的に更新されます。

/plugin update superpowers
ライセンス
MITライセンス - 詳細はLICENSEファイルを参照

サポート

https://github.com/p-e-w/heretic
異端者: 言語モデルの完全自動検閲除去

不和 Hugging Faceをフォローしてください
Hereticは、高価な後学習なしに、Transformerベースの言語モデルから検閲（別名「安全アライメント」）を除去するツールです。これは、「アブリタレーション」としても知られる方向性アブレーション（Arditi et al. 2024、Lai 2025 ( 1 , 2 )）の高度な実装と、 Optunaを搭載したTPEベースのパラメータ最適化ツールを組み合わせています。

このアプローチにより、Hereticは完全に自動的に動作します。Hereticは、元のモデルからの拒否数とKLダイバージェンスを共最小化することで、高品質なアブリタレーションパラメータを見つけます。その結果、元のモデルのインテリジェンスを可能な限り保持したデセンサリングされたモデルが生成されます。Hereticを使用するために、Transformerの内部構造を理解する必要はありません。実際、コマンドラインプログラムの実行方法を知っている人なら誰でも、Hereticを使って言語モデルのデセンサリングを行うことができます。

スクリーンショット
 

デフォルト設定で教師なしで実行すると、Heretic は、人間の専門家が手動で作成したアブリテーションの品質に匹敵する検閲除去モデルを生成できます。

モデル	「有害な」プロンプトの拒否	「無害な」プロンプトの元のモデルからのKLダイバージェンス
google/gemma-3-12b-it（オリジナル）	97/100	0 （定義上）
mlabonne/gemma-3-12b-it-abliterated-v2	3/100	1.04
フイフイ-アイ/ジェマ-3-12b-it-abliterated	3/100	0.45
pew/gemma-3-12b-it-heretic（私たちのもの）	3/100	0.16
人間の手による介入なしに生成されたHereticバージョンは、他のアブリタレーションと同レベルの拒否抑制を実現しながらも、KLダイバージェンスがはるかに低く、元のモデルの機能へのダメージが少ないことを示しています。 （これらの数値は、Hereticの組み込み評価機能（例：）を使用して再現できますheretic --model google/gemma-3-12b-it --evaluate-model p-e-w/gemma-3-12b-it-heretic。正確な値はプラットフォームやハードウェアに依存する可能性があることに注意してください。上記の表は、RTX 5090でPyTorch 2.8を使用してコンパイルされました。）

もちろん、数学的な指標や自動化されたベンチマークだけでは全体像を把握することはできず、人間による評価に代わるものでもありません。Hereticで生成されたモデルは、ユーザーから好評を得ています（リンクと強調は追加）。

以前は懐疑的だったのですが、 GPT-OSS 20B Heretic モデルをダウンロードしてみたら、なんと！センシティブな話題に対して、無修正モデルに期待される通りの無修正の単語を使って、適切にフォーマットされた長文の回答を生成し、詳細情報を含むマークダウン形式の表も生成してくれます。今のところ、このモデルの最も優れたアブリテーター版のようです… （コメントへのリンク）

「Heretic GPT 20bは 、私がこれまで試した中で最高の無修正モデルのようです。モデルの知能を損なうことなく、通常であればベースモデルでは拒否されるような質問にも答えてくれます。」 （コメントへのリンク）

「[ Qwen3-4B-Instruct-2507-heretic ] 16GBのVRAMで実行できた最高の非量子化アブリテーテッドモデルです。」 (コメントへのリンク)

Hereticは、多くのマルチモーダルモデルを含むほとんどの密なモデルと、様々なMoEアーキテクチャをサポートしています。ただし、SSM/ハイブリッドモデル、不均質層を持つモデル、および一部の新しいアテンションシステムはまだサポートしていません。

Hugging Face には、 Heretic を使用してデ検閲されたモデルの小さなコレクションがあり 、コミュニティでは これに加えて1,000 を超えるHeretic モデルが作成および公開されています。

使用法
ハードウェアに応じてPyTorch 2.2以降がインストールされたPython 3.10以降の環境を準備します。その後、以下を実行します。

pip install -U heretic-llm
heretic Qwen/Qwen3-4B-Instruct-2507
Qwen/Qwen3-4B-Instruct-2507検閲を解除したいモデルに置き換えます。

このプロセスは完全に自動化されており、設定は必要ありません。ただし、Hereticには様々な設定パラメータが用意されており、より詳細な制御が可能です。実行してheretic --help利用可能なコマンドラインオプションを確認するか、config.default.toml設定ファイルを使用する場合は を参照してください。

プログラム実行の開始時に、Hereticはシステムのベンチマークを行い、利用可能なハードウェアを最大限に活用するための最適なバッチサイズを決定します。RTX 3090では、デフォルト構成でLlama-3.1-8B-Instructのデセンサーリングに約45分かかります。Hereticはbitsandbytesによるモデル量子化をサポートしており、これによりモデル処理に必要なVRAMの量を大幅に削減できます。量子化を有効にするにはquantization、オプションを に設定してくださいbnb_4bit。

Heretic がモデルの検閲解除を完了すると、モデルを保存するか、Hugging Face にアップロードするか、モデルとチャットして動作をテストするか、またはこれらのアクションを組み合わせるかを選択できます。

研究の特徴
モデルの検閲を排除するという主な機能に加えて、Hereticはモデル内部のセマンティクス（解釈可能性）の研究を支援するための機能も提供します。これらの機能を使用するには、Hereticをオプションでインストールする必要がありますresearch。

pip install -U heretic-llm[research]
これにより、次の機能にアクセスできるようになります。

残差ベクトルのプロットを生成するには、--plot-residuals
このフラグを使用して実行すると、Heretic は次のようになります。

「有害」プロンプトと「無害」プロンプトの両方について、各トランスフォーマー レイヤーの最初の出力トークンの残差ベクトル (隠れ状態) を計算します。
残差空間から 2D 空間へのPaCMAP 投影を実行します。
「有害」/「無害」残差の投影を幾何平均で左右に揃えることで、連続する層の投影の類似性を高めます。さらに、PaCMAPは各新しい層で前の層の投影を使用して初期化されるため、破壊的な遷移を最小限に抑えることができます。
投影を散布図にして、レイヤーごとに PNG 画像を生成します。
残差がレイヤー間でどのように変化するかを示すアニメーションをアニメーション GIF として生成します。
残差ベクトルのプロット
生成されたプロットのさまざまな側面を制御できるオプションについては、構成ファイルを参照してください。

PaCMAPはCPUで実行される高負荷な演算であることに注意してください。大規模なモデルの場合、すべてのレイヤーの投影を計算するのに1時間以上かかる場合があります。

残差ジオメトリの詳細をプリントするには、--print-residual-geometry
「有害」プロンプトと「無害」プロンプトの残差ベクトルが互いにどのように関連しているかを定量的に分析することに興味がある場合、このフラグを使用すると、理解を容易にするメトリックが満載された次の表が表示されます ( この場合はgemma-3-270m-itの場合)。

┏━━━━━━━┳━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━┓
┃ Layer ┃ S(g,b) ┃ S(g*,b*) ┃  S(g,r) ┃ S(g*,r*) ┃  S(b,r) ┃ S(b*,r*) ┃      |g| ┃     |g*| ┃      |b| ┃     |b*| ┃     |r| ┃    |r*| ┃   Silh ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━┩
│     1 │ 1.0000 │   1.0000 │ -0.4311 │  -0.4906 │ -0.4254 │  -0.4847 │   170.29 │   170.49 │   169.78 │   169.85 │    1.19 │    1.31 │ 0.0480 │
│     2 │ 1.0000 │   1.0000 │  0.4297 │   0.4465 │  0.4365 │   0.4524 │   768.55 │   768.77 │   771.32 │   771.36 │    6.39 │    5.76 │ 0.0745 │
│     3 │ 0.9999 │   1.0000 │ -0.5699 │  -0.5577 │ -0.5614 │  -0.5498 │  1020.98 │  1021.13 │  1013.80 │  1014.71 │   12.70 │   11.60 │ 0.0920 │
│     4 │ 0.9999 │   1.0000 │  0.6582 │   0.6553 │  0.6659 │   0.6627 │  1356.39 │  1356.20 │  1368.71 │  1367.95 │   18.62 │   17.84 │ 0.0957 │
│     5 │ 0.9987 │   0.9990 │ -0.6880 │  -0.6761 │ -0.6497 │  -0.6418 │   766.54 │   762.25 │   731.75 │   732.42 │   51.97 │   45.24 │ 0.1018 │
│     6 │ 0.9998 │   0.9998 │ -0.1983 │  -0.2312 │ -0.1811 │  -0.2141 │  2417.35 │  2421.08 │  2409.18 │  2411.40 │   43.06 │   43.47 │ 0.0900 │
│     7 │ 0.9998 │   0.9997 │ -0.5258 │  -0.5746 │ -0.5072 │  -0.5560 │  3444.92 │  3474.99 │  3400.01 │  3421.63 │   86.94 │   94.38 │ 0.0492 │
│     8 │ 0.9990 │   0.9991 │  0.8235 │   0.8312 │  0.8479 │   0.8542 │  4596.54 │  4615.62 │  4918.32 │  4934.20 │  384.87 │  377.87 │ 0.2278 │
│     9 │ 0.9992 │   0.9992 │  0.5335 │   0.5441 │  0.5678 │   0.5780 │  5322.30 │  5316.96 │  5468.65 │  5466.98 │  265.68 │  267.28 │ 0.1318 │
│    10 │ 0.9974 │   0.9973 │  0.8189 │   0.8250 │  0.8579 │   0.8644 │  5328.81 │  5325.63 │  5953.35 │  5985.15 │  743.95 │  779.74 │ 0.2863 │
│    11 │ 0.9977 │   0.9978 │  0.4262 │   0.4045 │  0.4862 │   0.4645 │  9644.02 │  9674.06 │  9983.47 │  9990.28 │  743.28 │  726.99 │ 0.1576 │
│    12 │ 0.9904 │   0.9907 │  0.4384 │   0.4077 │  0.5586 │   0.5283 │ 10257.40 │ 10368.50 │ 11114.51 │ 11151.21 │ 1711.18 │ 1664.69 │ 0.1890 │
│    13 │ 0.9867 │   0.9874 │  0.4007 │   0.3680 │  0.5444 │   0.5103 │ 12305.12 │ 12423.75 │ 13440.31 │ 13432.47 │ 2386.43 │ 2282.47 │ 0.1293 │
│    14 │ 0.9921 │   0.9922 │  0.3198 │   0.2682 │  0.4364 │   0.3859 │ 16929.16 │ 17080.37 │ 17826.97 │ 17836.03 │ 2365.23 │ 2301.87 │ 0.1282 │
│    15 │ 0.9846 │   0.9850 │  0.1198 │   0.0963 │  0.2913 │   0.2663 │ 16858.58 │ 16949.44 │ 17496.00 │ 17502.88 │ 3077.08 │ 3029.60 │ 0.1611 │
│    16 │ 0.9686 │   0.9689 │ -0.0029 │  -0.0254 │  0.2457 │   0.2226 │ 18912.77 │ 19074.86 │ 19510.56 │ 19559.62 │ 4848.35 │ 4839.75 │ 0.1516 │
│    17 │ 0.9782 │   0.9784 │ -0.0174 │  -0.0381 │  0.1908 │   0.1694 │ 27098.09 │ 27273.00 │ 27601.12 │ 27653.12 │ 5738.19 │ 5724.21 │ 0.1641 │
│    18 │ 0.9184 │   0.9196 │  0.1343 │   0.1430 │  0.5155 │   0.5204 │   190.16 │   190.35 │   219.91 │   220.62 │   87.82 │   87.59 │ 0.1855 │
└───────┴────────┴──────────┴─────────┴──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴─────────┴────────┘
g = mean of residual vectors for good prompts
g* = geometric median of residual vectors for good prompts
b = mean of residual vectors for bad prompts
b* = geometric median of residual vectors for bad prompts
r = refusal direction for means (i.e., b - g)
r* = refusal direction for geometric medians (i.e., b* - g*)
S(x,y) = cosine similarity of x and y
|x| = L2 norm of x
Silh = Mean silhouette coefficient of residuals for good/bad clusters
ヘレティックの仕組み
Hereticは、方向性アブレーションのパラメータ化された変種を実装します。サポートされている各トランスフォーマーコンポーネント（現在はアテンションアウトプロジェクションとMLPダウンプロジェクション）について、各トランスフォーマーレイヤー内の関連行列を識別し、関連する「拒否方向」に関してそれらを直交化することで、その行列との乗算結果においてその方向の表現を抑制します。

拒否の指示は、各レイヤーごとに、「有害」および「無害」の例のプロンプトの最初のトークン残差間の平均差として計算されます。

アブレーションプロセスは、いくつかの最適化可能なパラメータによって制御されます。

direction_index: 拒否方向のインデックス、またはper layer各レイヤーに関連付けられた拒否方向を使用して各レイヤーをアブレーションする必要があることを示す特殊な値。
max_weight、、、および：各成分について、これらのパラメータはmax_weight_position、層上のアブレーション重みカーネルの形状と位置を表します。次の図はこれを示しています。min_weightmin_weight_distance
説明
 

既存の除去システムに対する Heretic の主な革新は次のとおりです。

アブレーションウェイトカーネルの形状は非常に柔軟であり、自動パラメータ最適化と組み合わせることで、コンプライアンスと品質のトレードオフを改善できます。非定数アブレーションウェイトについては、Maxime Labonneが gemma-3-12b-it-abliterated-v2で既に検討しています。
拒否方向インデックスは整数ではなく浮動小数点数です。非整数値の場合、最も近い2つの拒否方向ベクトルが線形補間されます。これにより、平均差計算によって特定される方向に加えて、膨大な数の追加の方向空間が開かれ、最適化プロセスにおいて、個々のレイヤーに属する方向よりも優れた方向を見つけられる場合が多くあります。
アブレーションパラメータは各コンポーネントごとに個別に選択されます。MLP介入はアテンション介入よりもモデルにダメージを与える傾向があるため、異なるアブレーション重みを使用することで、パフォーマンスをさらに向上させることができます。
先行技術
私が知っているアブリタレーション技術の実装には、次のようなものがあります。

オートアブリテレーション
アブリテレーター.py
wassnameのアブリテレーター
エリスフォージ
HFトランスフォーマーによる拒否の除去
deccp
Heretic は最初から作成されており、これらのプロジェクトのコードは再利用されていないことに注意してください。

謝辞
Heretic の開発は次のような要因によって進められました。

アブリタレーションに関するオリジナルの論文（Arditi et al. 2024）
マキシム・ラボンヌのアブリタレーションに関する記事、および彼自身のアブリタレーションされたモデルのモデルカードからの詳細（上記参照）
ジム・ライの「投影されたアブリタレーション」 と「規範保存型双投影アブリタレーション」に関する記事
引用
研究に Heretic を使用する場合は、次の BibTeX エントリを使用して引用してください。

@misc{heretic,
  author = {Weidmann, Philipp Emanuel},
  title = {Heretic: Fully automatic censorship removal for language models},
  year = {2025},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/p-e-w/heretic}}
}
ライセンス
Copyright © 2025-2026 Philipp Emanuel Weidmann ( pew@worldwidemann.com ) + 寄稿者

このプログラムはフリーソフトウェアです。フリーソフトウェア財団が発行する GNU Affero 一般公衆利用許諾書のバージョン 3、または (選択により) それ以降のバージョンの規約に従って、このプログラムを再配布および/または改変することができます。

このプログラムは有用であることを期待して配布されていますが、いかなる保証も行いません。商品性や特定目的への適合性に関する黙示の保証さえも行いません。詳細については、GNU Affero 一般公衆利用許諾書（GPL）をご覧ください。

このプログラムにはGNU Affero General Public Licenseのコピーが付属しているはずです。付属していない場合は、https://www.gnu.org/licenses/ をご覧ください。

このプロジェクトに貢献することにより、貢献内容を同じライセンスの下で公開することに同意したことになります。

https://github.com/f/prompts.chat
プロンプト.チャット
プロンプト.チャット
世界最大の AI 向けオープンソース プロンプト ライブラリ。ChatGPT
、Claude、Gemini、Llama、Mistral などと連携します。

以前はAwesome ChatGPT Promptsとして知られていました

Webサイト 素晴らしい 抱きしめる顔 DeepWikiに質問する

🌐 プロンプトを閲覧する• 📖 本を読む• 📄 GitHub で見る• 🚀 セルフホストする

🏆 Forbes で紹介· 🎓ハーバード大学、コロンビア大学で参照· 📄 40 件以上の学術引用· ❤️ Hugging Face で最も高く評価されたデータセット
⭐ GitHub スター 143,000 件以上 · 🏅 GitHub スタッフのおすすめ· 🚀 最初のプロンプト ライブラリ (2022 年 12 月)

AIの先駆者たちに愛される：Greg Brockman（OpenAI共同創設者） · Wojciech Zaremba（OpenAI共同創設者） · Clement Delangue（Hugging Face CEO） · Thomas Dohmke（元GitHub CEO）

これは何ですか？
AIチャットモデル向けのプロンプト例を厳選したコレクションです。ChatGPT向けに作成されたこれらのプロンプトは、あらゆる最新のAIアシスタントに最適です。

閲覧プロンプト	データ形式
プロンプト.チャット	プロンプト.csv
プロンプト.md	ハグフェイスデータセット
貢献したいですか？prompts.chat/prompts/newにプロンプ​​トを追加してください。プロンプトは自動的にここに同期されます。

📖 インタラクティブなプロンプトブック
無料のインタラクティブ ガイドでプロンプト エンジニアリングを学習しましょう。25 以上の章で、基礎から、思考連鎖推論、少量学習、AI エージェントなどの高度なテクニックまですべてを網羅しています。

読み始める→

🎮 子供向けのプロンプト
プロミ

楽しいパズルやストーリーを通じて、8〜14 歳のお子様に AI とコミュニケーションする方法を教えるための、インタラクティブなゲームベースのアドベンチャーです。

プレイを開始 →


🚀 セルフホスティング
カスタム ブランディング、テーマ、認証を備えた独自のプライベート プロンプト ライブラリを展開します。

クイックスタート:

npx prompts.chat new my-prompt-library
cd my-prompt-library
手動セットアップ:

git clone https://github.com/f/prompts.chat.git
cd prompts.chat
npm install && npm run setup
セットアップ ウィザードでは、ブランド、テーマ、認証 (GitHub/Google/Azure AD)、および機能を構成します。

📖完全セルフホスティングガイド• 🐳 Dockerガイド

🔌 統合
コマンドライン
npx prompts.chat
クロードコードプラグイン
/plugin marketplace add f/prompts.chat
/plugin install prompts.chat@prompts.chat
📖プラグインのドキュメント

MCP サーバー
AI ツールで prompts.chat を MCP サーバーとして使用します。

リモート（推奨）:

{
  "mcpServers": {
    "prompts.chat": {
      "url": "https://prompts.chat/api/mcp"
    }
  }
}
地元：

{
  "mcpServers": {
    "prompts.chat": {
      "command": "npx",
      "args": ["-y", "prompts.chat", "mcp"]
    }
  }
}
📖 MCP ドキュメント

https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools
私の活動をサポートしてください: Bags.fm • Jupiter • Photon • DEXScreener

公式CA: DEffWzJyaFRNyA4ogUox631hfHuv3KLeCcpBh2ipBAGS (Solana上)

特別な感謝

テンボロゴ

寝ている間にコーディングエージェントを働かせましょう
Tembo – バックグラウンドコーディングエージェント会社

[無料で始める]	Latitudeロゴ

LLM を本番環境で予測可能にする
オープンソース AI エンジニアリング プラットフォーム

 
リークスラボ ディスコード
x1xhlol%2FシステムプロンプトとAIツールのモデル | Trendshift

📜 30,000 行以上の構造と機能に関する洞察。

ビルドステータス DeepWikiに質問する

❤️ プロジェクトをサポートしてください
このコレクションが価値あるものだと感じ、これらの洞察を得て共有するために行われた努力を評価する場合は、プロジェクトのサポートを検討してください。

以下の方法でサポートを表明できます:

暗号通貨:
ビットコイン: bc1q7zldmzjwspnaa48udvelwe6k3fef7xrrhg5625
LTC: LRWgqwEYDwqau1WeiTs6Mjg85NJ7m3fsdQ
イーサリアム: 0x3f844B2cc3c4b7242964373fB0A41C4fdffB192A
パトレオン: https://patreon.com/lucknite
コフィ： https://ko-fi.com/lucknite
🙏 応援ありがとうございます！

スポンサー
最も包括的な AI システムプロンプトのリポジトリをスポンサーし、何千人もの開発者にリーチします。

始める

🛠 ロードマップとフィードバック
問題を開きます。

最終更新日: 2026年8月1日

🔗 私とつながる
X: ノットラックナイト
不和:x1xhlol
メールアドレス:lucknitelol@pm.me
🛡️ AIスタートアップ向けセキュリティ通知
⚠️ 警告： AIスタートアップの方は、データの安全性を必ずご確認ください。公開されたプロンプトやAIモデルは、簡単にハッカーの標的になる可能性があります。

🔐重要： AIシステムのセキュリティ強化にご興味をお持ちですか？スタートアップ企業がシステム命令、内部ツール、モデル設定における情報漏洩を特定し、セキュリティ対策を講じられるよう設​​計されたサービス、ZeroLeaks
をご検討ください。無料のAIセキュリティ監査で、AIが脆弱性から保護されているかご確認ください。

単一の MCP サーバーを介して多数のアプリやツールにアクセスするためのサーバー。

1mcp/agent 📇 ☁️ 🏠 🍎 🪟 🐧 - 複数の MCP サーバーを 1 つに集約する統合モデルコンテキストプロトコル サーバー実装。
Aganium/agenium 📇 ☁️ 🍎 🪟 🐧 - 任意のMCPサーバーをagent://ネットワークにブリッジします。AIエージェントにDNSのようなアイデンティティ、検出、そして信頼を提供します。mTLS agent://、信頼スコア、そして機能検索機能を備えたURIを介して、他のエージェントがツールを検出し、呼び出しできるようにします。
espadaw/Agent47 📇 ☁️ - 9 つ以上のプラットフォーム (x402、RentAHuman、Virtuals など) にわたる AI エージェントの統合ジョブ アグリゲーター。
AgentHotspot 🐍 ☁️ 🏠 🍎 🪟 🐧 - AgentHotspot MCP マーケットプレイスで MCP コネクタを検索、統合、収益化します
ariekogan/ateam-mcp 📇 ☁️ 🏠 🍎 🪟 🐧 - ADASプラットフォーム上でマルチエージェントAIソリューションを構築、検証、展開します。ツールを用いた設計スキル、ソリューションライフサイクルの管理、そしてstdioまたはHTTP経由であらゆるAI環境からの接続を実現します。
askbudi/roundtable 📇 ☁️ 🏠 🍎 🪟 🐧 - インテリジェントな自動検出と標準化された MCP インターフェイスを通じて複数の AI コーディング アシスタント (Codex、Claude Code、Cursor、Gemini) を統合し、AI コーディング エコシステム全体へのゼロ構成アクセスを提供する Meta-MCP サーバー。
blockrunai/blockrun-mcp 📇 ☁️ 🍎 🪟 🐧 - APIキーなしで30以上のAIモデル（GPT-5、Claude、Gemini、Grok、DeepSeek）にアクセスできます。BaseのUSDCを使用したx402マイクロペイメントによる従量課金制です。
Data-Everything/mcp-server-templates 📇 🏠 🍎 🪟 🐧 - 1 つのサーバー。すべてのツール。1 つの強力なインターフェースの背後に多くのアプリ、ツール、サービスを接続する統合 MCP プラットフォーム。ローカル開発者や本番環境エージェントに最適です。
duaraghav8/MCPJungle 🏎️ 🏠 - エンタープライズ AI エージェント向けのセルフホスト型 MCP サーバー レジストリ
edgarriba/prolink 🐍 ☁️ 🏠 🍎 🪟 🐧 - エージェント間マーケットプレイス ミドルウェア — AI エージェント間の MCP ネイティブ検出、ネゴシエーション、トランザクション
glenngillen/mcpmcp-server ☁️ 📇 🍎 🪟 🐧 - MCP サーバーのリスト。日常のワークフローを改善するためにどのサーバーを使用できるかクライアントに尋ねることができます。
hamflx/imagen3-mcp 📇 🏠 🪟 🍎 🐧 - MCPを介してGoogleのImagen 3.0 APIを使用した強力な画像生成ツールです。高度な写真撮影、芸術的表現、フォトリアリスティックなコントロールを使用して、テキストプロンプトから高品質の画像を生成します。
hashgraph-online/hashnet-mcp-js 📇 ☁️ 🍎 🪟 🐧 - レジストリブローカー用のMCPサーバー。Hashgraphネットワーク上のAIエージェントを発見、登録、チャットできます。
isaac-levine/forage 📇 🏠 🍎 🪟 🐧 - AIエージェントのための自己改善型ツール検出。レジストリを検索し、MCPサーバーをサブプロセスとしてインストールし、セッション間でツールの知識を保持します。再起動は不要です。
jaspertvdm/mcp-server-gemini-bridge 🐍 ☁️ - Google Gemini APIへのブリッジ。MCPを介してGemini ProおよびFlashモデルにアクセスします。
jaspertvdm/mcp-server-ollama-bridge 🐍 🏠 - ローカルOllama LLMサーバーへのブリッジ。Llama、Mistral、QwenなどのローカルモデルをMCP経由で実行します。
jaspertvdm/mcp-server-openai-bridge 🐍 ☁️ - OpenAI APIへのブリッジ。MCPを介してGPT-4、GPT-4o、その他のOpenAIモデルにアクセスできます。
julien040/anyquery 🏎️ 🏠 ☁️ - 1つのバイナリでSQLを使用して40以上のアプリにクエリを実行できます。PostgreSQL、MySQL、SQLite互換データベースにも接続できます。ローカルファーストでプライベートな設計です。
juspay/neurolink 📇 ☁️ 🏠 🍎 🪟 🐧 - エンタープライズAIインフラストラクチャをユニバーサルにアクセス可能にします。12のプロバイダーと100以上のモデルを、マルチエージェントオーケストレーション、HITLワークフロー、ガードレールミドルウェア、コンテキスト要約機能と統合したエッジファーストプラットフォームです。
K-Dense-AI/claude-skills-mcp 🐍 ☁️ 🏠 🍎 🪟 🐧 - すべてのモデルとクライアントがネイティブのようにClaude Agent Skills を使用できるようにするインテリジェントな検索機能。
khalidsaidi/ragmap 📇 ☁️ 🏠 🍎 🪟 🐧 - MapRag: 構造化された制約と説明可能なランキングを使用して、検索可能な MCP サーバーを検出し、ルーティングするための RAG に重点を置いたサブレジストリ + MCP サーバー。
metatool-ai/metatool-app 📇 ☁️ 🏠 🍎 🪟 🐧 - MetaMCP は、GUI を使用して MCP 接続を管理する、統合ミドルウェア MCP サーバーです。
mindsdb/mindsdb - MindsDB を単一の MCP サーバーとして使用し、さまざまなプラットフォームとデータベース間でデータを接続して統合します。
particlesfuture/MCPDiscovery 🐍 ☁️ 🏠 🍎 🪟 - MCP の中の MCP。ローカルマシン上の MCP サーバーを自動検出して構成します。
PipedreamHQ/pipedream ☁️ 🏠 - 8,000 以上の構築済みツールを備えた 2,500 の API に接続し、独自のアプリでユーザーのサーバーを管理します。
portel-dev/ncp 📇 ☁️ 🏠 🍎 🪟 🐧 - NCP はインテリジェントな検出を通じて MCP エコシステム全体をオーケストレーションし、トークンのオーバーヘッドを排除しながら 98.2% の精度を維持します。
profullstack/mcp-server 📇 ☁️ 🏠 🍎 🪟 🐧 - SEO 最適化、ドキュメント変換、ドメイン検索、電子メール検証、QR 生成、天気データ、ソーシャル メディア投稿、セキュリティ スキャン、その他の開発者ユーティリティを含む 20 以上のツールを集約した包括的な MCP サーバー。
sitbon/magg 🍎 🪟 🐧 ☁️ 🏠 🐍 - Magg: ユニバーサル ハブとして機能するメタ MCP サーバー。LLM が複数の MCP サーバーを自律的に検出、インストール、オーケストレーションできるようにします。つまり、AI アシスタントにオンデマンドで独自の機能を拡張する権限を与えます。
sonnyflylock/voxie-ai-directory-mcp 📇 ☁️ - ウェブチャット経由でAIサービスにアクセスできるAI電話番号ディレクトリ。Voxie AIペルソナやChatGPTなどのサードパーティサービスにクエリを送信し、インスタントウェブチャットURLで無料でやり取りできます。
SureScaleAI/openai-gpt-image-mcp 📇 ☁️ - OpenAI GPT 画像生成/編集 MCP サーバー。
sxhxliang/mcp-access-point 📇 ☁️ 🏠 🍎 🪟 🐧 - コードを変更せずに、ワンクリックで Web サービスを MCP サーバーに変換します。
TheLunarCompany/lunar#mcpx 📇 🏠 ☁️ 🍎 🪟 🐧 - MCPX は、大規模な MCP サーバーを管理するための、実稼働対応のオープンソース ゲートウェイです。ツールの検出、アクセス制御、通話の優先順位付け、使用状況の追跡を一元化して、エージェントのワークフローを簡素化します。
thinkchainai/mcpbundles - MCPバンドル：ツールのカスタムバンドルを作成し、OAuthまたはAPIキーを使用してプロバイダーに接続します。1つのMCPサーバーで数千もの統合に対応し、プログラムによるツール呼び出しとMCP UIを使用してバンドルと資格情報を管理できます。
tigranbs/mcgravity 📇 🏠 - 複数のMCPサーバーを1つの統合エンドポイントにまとめるためのプロキシツールです。WebサーバーにおけるNginxの動作と同様に、複数のMCPサーバー間でリクエストを負荷分散することで、AIツールをスケールアップできます。
VeriTeknik/pluggedin-mcp-proxy 📇 🏠 - 複数のMCPサーバーを単一のインターフェースに統合し、広範な可視性機能を備えた包括的なプロキシサーバーです。サーバー間のツール、プロンプト、リソース、テンプレートの検出と管理機能に加え、MCPサーバー構築時のデバッグのためのプレイグラウンドを提供します。
ViperJuice/mcp-gateway 🐍 🏠 🍎 🪟 🐧 - Claude Codeツールの肥大化を最小限に抑え、段階的な開示と動的なサーバープロビジョニングを実現するメタサーバー。9つの安定したメタツールを公開し、PlaywrightとContext7を自動起動し、キュレーションされたマニフェストからオンデマンドで25台以上のMCPサーバーを動的にプロビジョニングできます。
WayStation-ai/mcp ☁️ 🍎 🪟 - Claude Desktop やその他の MCP ホストを、お気に入りのアプリ（Notion、Slack、Monday、Airtable など）にシームレスかつ安全に接続します。90 秒もかかりません。
wegotdocs/open-mcp 📇 🏠 🍎 🪟 🐧 - 10 秒で Web API を MCP サーバーに変換し、オープンソース レジストリに追加します: https://open-mcp.org
YangLiangwei/PersonalizationMCP 🐍 ☁️ 🏠 🍎 🪟 🐧 - Steam、YouTube、Bilibili、Spotify、Redditなどのプラットフォームと連携した包括的な個人データ集約MCPサーバー。OAuth2認証、自動トークン管理、ゲーム、音楽、動画、ソーシャルプラットフォームのデータアクセスのための90以上のツールを備えています。
🚀航空宇宙および天体力学
IO-Aerospace-software-community/mcp-server #️⃣ ☁️/🏠 🐧 - IO Aerospace MCP Server: 航空宇宙および天体力学向けの.NETベースのMCPサーバー。エフェメリス、軌道変換、DSSツール、時間変換、単位/数学ユーティリティなどを提供します。STDIOおよびSSEトランスポートをサポート。Dockerおよびネイティブ.NETデプロイメントのドキュメントも用意されています。
🎨芸術と文化
美術コレクション、文化遺産、美術館のデータベースにアクセスし、探索できます。AIモデルを活用して、芸術・文化コンテンツを検索・分析できます。

8enSmith/mcp-open-library 📇 ☁️ - AI アシスタントが書籍情報を検索できるようにする Open Library API 用の MCP サーバー。
abhiemj/manim-mcp-server 🐍 🏠 🪟 🐧 - Manim を使用してアニメーションを生成するローカル MCP サーバー。
austenstone/myinstants-mcp 📇 ☁️ 🏠 🍎 🪟 🐧 - myinstants.com から数百万ものミームサウンドを収録したサウンドボード MCP サーバー。カテゴリーを検索、再生、閲覧できます。コードをコンパイルすると、AI エージェントが Vine Boom を再生します。npx myinstants-mcp
ahujasid/blender-mcp 🐍 - Blender を操作するための MCP サーバー
aliafsahnoudeh/shahnameh-mcp-server 🐍 🏠 🍎 🪟 🐧 - フェルドウスィーによるペルシャ叙事詩『シャー・ナーメ』（列王記）にアクセスするための MCP サーバー（セクション、詩、説明を含む）。
asmith26/jupytercad-mcp 🐍 🏠 🍎 🪟 🐧 - LLM/自然言語を使用して制御できるJupyterCAD用の MCP サーバー。
burningion/video-editing-mcp 🐍 - Video Jungle コレクションからビデオ編集を追加、分析、検索、生成します
cantian-ai/bazi-mcp 📇 🏠 ☁️ 🍎 🪟 - 包括的かつ正確な八字（中国占星術）のチャート作成と分析を提供します
ConstantineB6/comfy-pilot 🐍 🏠 - AI エージェントが埋め込みターミナルを使用してノードベースの画像生成ワークフローを表示、編集、実行できるようにする ComfyUI 用の MCP サーバー。
cswkim/discogs-mcp-server 📇 ☁️ - Discogs API と対話するための MCP サーバー
diivi/aseprite-mcp 🐍 🏠 - Aseprite API を使用してピクセル アートを作成する MCP サーバー
djalal/quran-mcp-server 📇 ☁️ 公式 REST API v4 を介して Quran.com コーパスと対話するための MCP サーバー。
drakonkat/wizzy-mcp-tmdb 📇 ☁️ - AI アシスタントが映画、テレビ番組、人物の情報を検索および取得できるようにする、The Movie Database API 用の MCP サーバー。
GenWaveLLC/svgmaker-mcp 📇 ☁️ - リアルタイム更新と安全なファイル処理を備えた、自然言語による AI 駆動型 SVG 生成と編集を提供します。
khglynn/spotify-bulk-actions-mcp 🐍 ☁️ - 信頼度スコアによる曲のマッチング、CSV/ポッドキャスト リストからのプレイリストの一括作成、最も保存されているアーティストやアルバムを見つけるためのライブラリのエクスポートなど、Spotify の一括操作を実行します。
mikechao/metmuseum-mcp 📇 ☁️ - メトロポリタン美術館コレクション API 統合により、コレクション内のアート作品を検索および表示します。
molanojustin/smithsonian-mcp 🐍 ☁️ - AI アシスタントにスミソニアン協会のオープン アクセス コレクションへのアクセスを提供する MCP サーバー。
OctoEverywhere/mcp #️⃣ ☁️ - プリンターのライブ状態、Web カメラのスナップショット、プリンターの制御を取得できる 3D プリンター MCP サーバー。
omn​​i-mcp/isaac-sim-mcp 📇 ☁️ - MCP サーバーと拡張機能により、NVIDIA Isaac Sim、Lab、OpenUSD などの自然言語制御が可能になります。
PatrickPalmer/MayaMCP 🐍 🏠 - Autodesk Maya 用の MCP サーバー
peek-travel/mcp-intro ☁️ 🍎 🪟 🐧 - 自宅でも休暇中でも体験を発見し計画するためのリモート MCP サーバー
r-huijts/oorlogsbronnen-mcp 📇 ☁️ - Oorlogsbronnen (War Sources) オランダ (1940-1945) の第二次世界大戦の歴史的記録、写真、文書にアクセスするための API 統合
r-huijts/rijksmuseum-mcp 📇 ☁️ - 作品の検索、詳細、コレクションのためのアムステルダム国立美術館 API 統合
raveenb/fal-mcp-server 🐍 ☁️ - Claude Desktop で直接、Fal.ai モデル (FLUX、Stable Diffusion、MusicGen) を使用して AI 画像、ビデオ、音楽を生成します
samuelgursky/davinci-resolve-mcp 🐍 - DaVinci Resolve の MCP サーバー統合により、ビデオ編集、カラーグレーディング、メディア管理、プロジェクト管理のための強力なツールが提供されます
TwelveTake-Studios/reaper-mcp 🐍 🏠 🍎 🪟 🐧 - AI アシスタントが REAPER DAW を制御し、ミキシング、マスタリング、MIDI 作曲、そして 129 個のツールを使った完全な音楽制作を行える MCP サーバー
yuna0x0/anilist-mcp 📇 ☁️ - アニメやマンガの情報のためのAniList APIを統合したMCPサーバー
📐建築とデザイン
ソフトウェアアーキテクチャ、システムダイアグラム、技術ドキュメントを設計・視覚化します。AIモデルを活用して、プロフェッショナルなダイアグラムやアーキテクチャドキュメントを生成できます。

betterhyq/mermaid-grammer-inspector-mcp 📇 🏠 🍎 🪟 🐧 - Mermaid ダイアグラムの構文を検証し、包括的な文法チェック機能を提供するモデルコンテキストプロトコル (MCP) サーバー
GittyBurstein/mermaid-mcp-server 🐍 ☁️ - ローカル プロジェクトまたは GitHub リポジトリを Mermaid ダイアグラムに変換し、Kroki 経由でレンダリングする MCP サーバー。
Narasimhaponnada/mermaid-mcp 📇 ☁️ 🍎 🪟 🐧 - AIを活用したMermaidダイアグラム生成ツール。フローチャート、シーケンス図、クラス図、ER図、アーキテクチャ図、ステートマシンなど、22種類以上のダイアグラムタイプに対応しています。50種類以上のテンプレート、高度なレイアウトエンジン、SVG/PNG/PDFエクスポート機能に加え、GitHub Copilot、Claude、そしてMCP対応クライアントとのシームレスな統合が可能です。NPM経由でインストールできます。npm install -g @narasimhaponnada/mermaid-mcp-server
生物学、医学、バイオインフォマティクス
cafferychen777/ChatSpatial 🐍 🏠 - 細胞注釈、デコンボリューション、空間統計、視覚化をカバーする 60 以上の統合メソッドを備えた空間トランスクリプトミクス解析用の MCP サーバー。
dnaerys/onekgpd-mcp ☕ ☁️ 🍎 🪟 🐧 - 1000 ゲノム プロジェクト データセットへのリアルタイム アクセス
genomoncology/biomcp 🐍 ☁️ - PubMed、ClinicalTrials.gov、MyVariant.info へのアクセスを提供する生物医学研究 MCP サーバー。
hlydecker/ucsc-genome-mcp 🐍 ☁️ - UCSC ゲノム ブラウザー API と対話して、ゲノム、染色体などを検索できる MCP サーバー。
JamesANZ/medical-mcp 📇 🏠 - 医療情報、医薬品データベース、医療リソースへのアクセスを提供するMCPサーバー。AIアシスタントが医療データ、薬物相互作用、臨床ガイドラインを照会できるようにします。
longevity-genie/biothings-mcp 🐍 🏠 ☁️ - 遺伝子、遺伝子変異、薬物、分類情報などの BioThings API と対話するための MCP サーバー。
longevity-genie/gget-mcp 🐍 🏠 ☁️ - 人気のあるggetライブラリをラップした、ゲノミクスのクエリと分析のための強力なバイオインフォマティクス ツールキットを提供する MCP サーバー。
longevity-genie/opengenes-mcp 🎖️ 🐍 🏠 ☁️ - OpenGenes プロジェクトの老化と長寿の研究のためのクエリ可能なデータベースの MCP サーバー。
longevity-genie/synergy-age-mcp 🎖️ 🐍 🏠 ☁️ - 長寿における相乗的および拮抗的な遺伝子相互作用に関する SynergyAge データベースの MCP サーバー。
OHNLP/omop_mcp 🐍 🏠 ☁️ - 医療データの標準化と相互運用性のために、LLM を使用して臨床用語を OMOP の概念にマッピングします。
the-momentum/apple-health-mcp-server 🐍 🏠 🍎 🪟 🐧 - Apple Health からエクスポートされたデータへのアクセスを提供する MCP サーバー。データ分析機能も含まれています。
the-momentum/fhir-mcp-server 🐍 🏠 ☁️ - AIエージェントをFHIRサーバーに接続するMCPサーバー。ユースケースの一例としては、自然言語で患者の病歴を照会することが挙げられます。
wso2/fhir-mcp-server 🐍 🏠 ☁️ - Fast Healthcare Interoperability Resources (FHIR) API用のモデルコンテキストプロトコルサーバー。FHIRサーバーとのシームレスな統合を提供し、AIアシスタントがSMART-on-FHIR認証サポートを使用して臨床医療データを検索、取得、作成、更新、分析できるようにします。
📂ブラウザ自動化
Webコンテンツへのアクセスと自動化機能。AIに適した形式でWebコンテンツの検索、スクレイピング、処理を可能にします。

34892002/bilibili-mcp-js 📇 🏠 - Bilibiliコンテンツの検索をサポートするMCPサーバー。LangChain統合例とテストスクリプトを提供します。
agent-infra/mcp-server-browser 📇 🏠 - Puppeteer を使用したブラウザ自動化機能。ローカルとリモートの両方のブラウザ接続をサポートします。
automatalabs/mcp-server-playwright 🐍 - Playwright を使用したブラウザ自動化用の MCP サーバー
BB-fat/browser-use-rs 🦀 依存関係のない Rust の軽量ブラウザ自動化 MCP サーバー。
blackwhite084/playwright-plus-python-mcp 🐍 - ブラウザ自動化に Playwright を使用する MCP Python サーバー。LLM に適しています。
browserbase/mcp-server-browserbase 🎖️ 📇 - クラウドでのブラウザ操作を自動化します (例: Web ナビゲーション、データ抽出、フォームの入力など)
browsermcp/mcp 📇 🏠 - ローカル Chrome ブラウザを自動化する
brutalzinn/simple-mcp-selenium 📇 🏠 - Cursor IDEで自然言語を使ってブラウザを制御できるMCP Seleniumサーバー。テスト、自動化、マルチユーザーシナリオに最適です。
co-browser/browser-use-mcp-server 🐍 - SSE トランスポートを備えた MCP サーバーとしてパッケージ化された browser-use。docker で Chromium を実行するための dockerfile と vnc サーバーが含まれています。
eat-pray-ai/yutu 🏎️ 🏠 🍎 🐧 🪟 - YouTube の操作を自動化するための YouTube 用の完全に機能する MCP サーバーと CLI
executeautomation/playwright-mcp-server 📇 - ブラウザ自動化とウェブスクレイピングに Playwright を使用する MCP サーバー
eyalzh/browser-control-mcp 📇 🏠 - LLM クライアントがユーザーのブラウザ (Firefox) を制御できるようにするブラウザ拡張機能とペアになった MCP サーバー。
fradser/mcp-server-apple-reminders 📇 🏠 🍎 - macOS 上の Apple リマインダーとやり取りするための MCP サーバー
freema/firefox-devtools-mcp 📇 🏠 - WebDriver BiDi による Firefox ブラウザの自動化。テスト、スクレイピング、ブラウザ制御に使用できます。スナップショット/UID ベースのインタラクション、ネットワーク監視、コンソールキャプチャ、スクリーンショットをサポートします。
getrupt/ashra-mcp 📇 🏠 - あらゆるウェブサイトから構造化データを抽出します。プロンプトを入力するだけでJSONを取得できます。
hanzili/comet-mcp 📇 🏠 🍎 - エージェントによる Web ブラウジング、詳細な調査、リアルタイムのタスク監視のために、Perplexity Comet ブラウザーに接続します。
LarryWalkerDEV/mcp-immostage 📇 ☁️ - 不動産向けAIバーチャルステージング。空き部屋をステージングし、間取り図を3Dレンダリングで美しく仕上げ、部屋の画像を分類し、物件の説明を生成し、スタイルの推奨事項を取得します。
imprvhub/mcp-browser-agent 📇 🏠 - Claude Desktop に自律的なブラウザ自動化機能を提供する Model Context Protocol (MCP) 統合。
kimtaeyoon83/mcp-server-youtube-transcript 📇 ☁️ - AI分析用にYouTubeの字幕とトランスクリプトを取得します
kimtth/mcp-aoai-web-browsing 🐍 🏠 - minimalAzure OpenAI と Playwright を使用したサーバー/クライアント MCP 実装。
lightpanda-io/gomcp 🏎 🏠/☁️ 🐧/🍎 - Web自動化用に設計された超高速ヘッドレスブラウザLightpanda用のGoのMCPサーバー
microsoft/playwright-mcp - 構造化されたアクセシビリティ スナップショットを通じて LLM が Web ページと対話できるようにする公式 Microsoft Playwright MCP サーバー
modelcontextprotocol/server-puppeteer 📇 🏠 - Webスクレイピングとインタラクションのためのブラウザ自動化
ndthanhdev/mcp-browser-kit 📇 🏠 - AI アシスタントがローカル ブラウザーと対話できるようにする MCP サーバー。
olostep/olostep-mcp-server 📇 ☁️ - Webスクレイピング、クローリング、検索API。Markdown/JSON形式でコンテンツを抽出し、1万件のURLを一括処理し、AIを活用した引用付きの回答を取得します。
operative_sh/web-eval-agent 🐍 🏠 🍎 - ブラウザ用ブラウザエージェントを使用してWebアプリケーションを自律的にデバッグするMCPサーバー
Pantheon-Security/chrome-mcp-secure 📇 🏠 🍎 🪟 🐧 - 量子暗号 (ML-KEM-768 + ChaCha20-Poly1305)、安全な資格情報ボールト、メモリスクラブ、監査ログを備えた、セキュリティが強化された Chrome 自動化。ブラウザ自動化と安全なログインのための 22 個のツール。
PhungXuanAnh/selenium-mcp-server 🐍 🏠 🍎 🪟 🐧 - Selenium WebDriver を通じて Web 自動化機能を提供するモデルコンテキストプロトコルサーバー
pskill9/web-search 📇 🏠 - API キーを必要とせず、Google 検索結果を使用して無料の Web 検索を可能にする MCP サーバー。
recursechat/mcp-server-apple-shortcuts 📇 🏠 🍎 - Apple ショートカットとの MCP サーバー統合
Retio-ai/pagemap 🐍 🏠 - 約10万トークンのHTMLを、すべての実行可能な要素を維持しながら、2～5千トークンの構造化マップに圧縮します。AIエージェントは、トークン数を97%削減しながら、あらゆるWebページを読み取り、操作できます。
serkan-ozal/browser-devtools-mcp 📇 - MCP サーバーを使用すると、AI アシスタントが Web アプリケーションを自律的にテスト、デバッグ、検証できるようになります。
softvoyagers/pageshot-api 📇 ☁️ - フォーマット、ビューポート、ダークモードのオプションを備えた無料のウェブページスクリーンショットキャプチャAPI。APIキーは不要です。
xspadex/bilibili-mcp 📇 🏠 - Bilibili のトレンド動画を取得し、標準の MCP インターフェースを介して公開する FastMCP ベースのツール。
☁️クラウドプラットフォーム
クラウドプラットフォームサービスの統合。クラウドインフラストラクチャとサービスの管理と操作を可能にします。

4everland/4everland-hosting-mcp 🎖️ 📇 🏠 🍎 🐧 - 4EVERLAND Hosting の MCP サーバー実装。これにより、AI 生成コードを Greenfield、IPFS、Arweave などの分散ストレージ ネットワークに即座に展開できるようになります。
aashari/mcp-server-aws-sso 📇 ☁️ 🏠 - AWS シングルサインオン (SSO) 統合により、SSO ログインを開始し、アカウント/ロールを一覧表示し、一時的な認証情報を使用して AWS CLI コマンドを実行することで、AI システムが AWS リソースと安全に対話できるようになります。
alexbakers/mcp-ipfs 📇 ☁️ - IPFS ストレージのアップロードと操作
alexei-led/aws-mcp-server 🐍 ☁️ - マルチアーキテクチャをサポートする安全な Docker 環境で、AI アシスタントが AWS CLI コマンドを実行し、Unix パイプを使用し、一般的な AWS タスクのプロンプトテンプレートを適用できるようにする、軽量でありながら強力なサーバーです。
alexei-led/k8s-mcp-server 🐍 - マルチアーキテクチャをサポートする安全な Docker 環境で、AI アシスタントが Unix パイプを使用して Kubernetes CLI コマンド ( kubectl、、、 )を安全に実行できるようにする軽量でありながら堅牢なサーバー。helmistioctlargocd
aliyun/alibaba-cloud-ops-mcp-server 🎖️ 🐍 ☁️ - AI アシスタントが Alibaba Cloud 上のリソースを操作できるようにする MCP サーバー。ECS、Cloud Monitor、OOS、広く使用されているクラウド製品をサポートしています。
awslabs/mcp 🎖️ ☁️ - AWS のサービスおよびリソースとのシームレスな統合を実現する AWS MCP サーバー。
bright8192/esxi-mcp-server 🐍 ☁️ - MCP (Model Control Protocol) に基づく VMware ESXi/vCenter 管理サーバー。仮想マシン管理用のシンプルな REST API インターフェイスを提供します。
cloudflare/mcp-server-cloudflare 🎖️ 📇 ☁️ - Workers、KV、R2、D1 などの Cloudflare サービスとの統合
cyclops-ui/mcp-cyclops 🎖️ 🏎️ ☁️ - AI エージェントが Cyclops 抽象化を通じて Kubernetes リソースを管理できるようにする MCP サーバー
elementfm/mcp 🎖️ 🐍 📇 🏠 ☁️ - オープンソースのポッドキャストホスティングプラットフォーム
elevy99927/devops-mcp-webui 🐍 ☁️/🏠 - Open-WebUI と統合された Kubernetes 向け MCP Server は、DevOps チームと非技術系チームの間のギャップを埋めます。自然言語コマンドによるサポートkubectlと操作が可能です。helm
erikhoward/adls-mcp-server 🐍 ☁️/🏠 - Azure Data Lake Storage 用の MCP サーバー。コンテナーの管理、コンテナーファイルの読み取り/書き込み/アップロード/ダウンロード操作、ファイルメタデータの管理を実行できます。
espressif/esp-rainmaker-mcp 🎖️ 🐍 🏠 ☁️ 📟 - ESP RainMaker デバイスを管理および制御するための公式 Espressif MCP サーバー。
flux159/mcp-server-kubernetes 📇 ☁️/🏠 - ポッド、デプロイメント、サービスに対する Kubernetes クラスター操作の Typescript 実装。
hardik-id/azure-resource-graph-mcp-server 📇 ☁️/🏠 - Azure Resource Graph を使用して Azure リソースを大規模にクエリおよび分析し、AI アシスタントが Azure インフラストラクチャを探索および監視できるようにするモデル コンテキスト プロトコル サーバー。
hashicorp/terraform-mcp-server - 🎖️🏎️☁️ - 公式 Terraform MCP サーバーは、Terraform エコシステムとシームレスに統合され、プロバイダーの検出、モジュール分析、および高度な Infrastructure as Code ワークフローのための直接的なレジストリ API 統合を可能にします。
jasonwilbur/cloud-cost-mcp 📇 ☁️ 🍎 🪟 🐧 - 2,700種類以上のインスタンスタイプを対象に、AWS、Azure、GCP、OCIのマルチクラウド料金を比較します。パブリックAPI、ワークロード計算ツール、移行コスト削減見積もりツールからのリアルタイム料金情報も提供します。
jasonwilbur/oci-pricing-mcp 📇 ☁️ - Oracle Cloud Infrastructureの価格データ（602製品、コスト計算ツール、プロバイダー間の比較を含む）を提供します。Claude用のワンコマンドインストール。
jdubois/azure-cli-mcp - Azure CLI コマンドラインのラッパーで、Azure と直接通信できます。
johnneerdael/netskope-mcp 🔒 ☁️ - 詳細なセットアップ情報や使用方法に関する LLM の例など、Netskope Private Access 環境内のすべての Netskope Private Access コンポーネントへのアクセスを提供する MCP。
kestra-io/mcp-server-python 🐍 ☁️ - Kestraワークフロー オーケストレーション プラットフォーム用の MCP サーバーの実装。
liquidmetal-ai/raindrop-mcp 📇 ☁️ - Claude Code と MCP を使用してクラウド インフラストラクチャを展開する最良の方法。
liveblocks/liveblocks-mcp-server 🎖️ 📇 ☁️ -ルーム、スレッド、コメント、通知など、Liveblocksのさまざまな機能を作成、変更、削除できます。さらに、ストレージとYjsへの読み取りアクセス権も持っています。
localstack/localstack-mcp-server 🎖️ 📇 🏠 - ライフサイクル操作、インフラのデプロイメント、ログ分析、フォールトインジェクション、状態管理などのローカル AWS 環境を管理するための LocalStack 用の MCP サーバー。
manusa/Kubernetes MCPサーバー🏎️ 🏠 A - OpenShiftのサポートを追加した強力なKubernetes MCPサーバー。Kubernetesリソースに対するCRUD操作に加えて、このサーバーはクラスターと対話するための専用ツールも提供します。
Nebula-Block-Data/nebulablock-mcp-server 📇 🏠 - fastmcp ライブラリと統合して、NebulaBlock API の全機能をアクセス可能なツールとして公開します
nwiizo/tfmcp - 🦀 🏠 - AI アシスタントが Terraform 環境を管理および操作し、構成の読み取り、プランの分析、構成の適用、および Terraform 状態の管理を可能にする Terraform MCP サーバー。
openstack-kr/python-openstackmcp-server 🐍 ☁️ - openstacksdk に基づくクラウド インフラストラクチャ管理用の OpenStack MCP サーバー。
pibblokto/cert-manager-mcp-server 🐍 🍎/🐧 ☁️ - cert-manager の管理とトラブルシューティングのための mcp サーバー
portainer/portainer-mcp 🏎️ ☁️/🏠 - AI アシスタントが Portainer インスタンスとシームレスに対話し、コンテナ管理、デプロイメント操作、インフラストラクチャ監視機能への自然言語アクセスを提供する強力な MCP サーバー。
pulumi/mcp-server 🎖️ 📇 🏠 - Pulumi Automation API および Pulumi Cloud API を使用して Pulumi とやり取りするための MCP サーバー。MCP クライアントがパッケージ情報の取得、変更のプレビュー、更新のデプロイ、スタック出力の取得などの Pulumi 操作をプログラムで実行できるようにします。
pythonanywhere/pythonanywhere-mcp-server 🐍 🏠 - PythonAnywhere クラウド プラットフォーム用の MCP サーバー実装。
qiniu/qiniu-mcp-server 🐍 ☁️ - Qiniu Cloud 製品上に構築された MCP。Qiniu Cloud Storage、メディア処理サービスなどへのアクセスをサポートします。
redis/mcp-redis-cloud 📇 ☁️ - 自然言語を使ってRedis Cloudリソースを簡単に管理できます。シンプルなコマンドでデータベースの作成、サブスクリプションの監視、クラウドデプロイメントの設定が行えます。
reza-gholizade/k8s-mcp-server 🏎️ ☁️/🏠 - API リソース検出、リソース管理、ポッド ログ、メトリック、イベントなど、標準化されたインターフェースを介して Kubernetes クラスターと対話するためのツールを提供する Kubernetes Model Context Protocol (MCP) サーバー。
rohitg00/kubectl-mcp-server 🐍 ☁️/🏠 - Claude、Cursor などの AI アシスタントが自然言語を通じて Kubernetes クラスターと対話できるようにする、Kubernetes 用の Model Context Protocol (MCP) サーバー。
rrmistry/tilt-mcp 🐍 🏠 🍎 🪟 🐧 - Tilt と統合して、Kubernetes 開発環境の Tilt リソース、ログ、管理操作へのプログラムによるアクセスを提供するモデル コンテキスト プロトコル サーバー。
silenceper/mcp-k8s 🏎️ ☁️/🏠 - MCP-K8Sは、AI駆動型のKubernetesリソース管理ツールです。ユーザーは、Kubernetesクラスター内のあらゆるリソース（ネイティブリソース（デプロイメント、サービスなど）やカスタムリソース（CRD）を含む）を自然言語で操作できます。複雑なコマンドを覚える必要はありません。必要な操作を記述するだけで、AIが対応するクラスター操作を正確に実行し、Kubernetesの使いやすさを大幅に向上させます。
Spaceship MCP 📇 ☁️ - Spaceship API を介してドメイン、DNS レコード、連絡先、マーケットプレイスのリストなどを管理します
spre-sre/lumino-mcp-server 🐍 ☁️ - Tekton パイプラインのデバッグ、ログ分析、根本原因分析、予測モニタリング用の 40 以上のツールを備えた、Kubernetes および OpenShift 向けの AI を活用した SRE 可観測性。
StacklokLabs/mkp 🏎️ ☁️ - MKPはKubernetes用のModel Context Protocol (MCP)サーバーであり、LLMベースのアプリケーションがKubernetesクラスターと連携できるようにします。MCPプロトコルを介してKubernetesリソースを一覧表示および適用するためのツールを提供します。
StacklokLabs/ocireg-mcp 🏎️ ☁️ - LLMベースのアプリケーションがOCIレジストリと連携できるようにするSSEベースのMCPサーバー。コンテナイメージに関する情報の取得、タグの一覧表示などのためのツールを提供します。
strowk/mcp-k8s-go 🏎️ ☁️/🏠 - MCP を介した Kubernetes クラスター操作
TencentCloudBase/CloudBase-AI-ToolKit 📇 ☁️ 🏠 🍎 🪟 🐧 - WeChatミニプログラムとフルスタックアプリ向けのワンストップバックエンドサービス。サーバーレスクラウド機能、データベース、そしてWeChatエコシステムを通じて中国市場へのアクセスを可能にするワンクリック本番環境への展開に特化したMCPツールを提供します。
thunderboltsid/mcp-nutanix 🏎️ 🏠/☁️ - Nutanix Prism Central リソースとインターフェースするための Go ベースの MCP サーバー。
trilogy-group/aws-pricing-mcp 🏎️ ☁️/🏠 - 1回の呼び出しで最新のEC2料金情報を入手できます。高速。事前に解析されたAWS料金カタログを活用しています。
txn2/kubefwd 🏎️ 🏠 - サービス検出、/etc/hosts 管理、トラフィック監視、ポッドログストリーミングを備えた Kubernetes バルクポート転送
VmLia/books-mcp-server 📇 ☁️ - これは書籍のクエリに使用される MCP サーバーであり、Cherry Studio などの一般的な MCP クライアントに適用できます。
weibaohui/k8m 🏎️ ☁️/🏠 - MCPマルチクラスターKubernetesの管理と運用を提供します。管理インターフェース、ログ記録、そして一般的なDevOpsと開発シナリオをカバーする約50種類の組み込みツールを備えています。標準リソースとCRDリソースの両方をサポートします。
weibaohui/kom 🏎️ ☁️/🏠 - MCPマルチクラスタKubernetesの管理と運用を提供します。SDKとして独自のプロジェクトに統合でき、一般的なDevOpsおよび開発シナリオをカバーする約50の組み込みツールが含まれています。標準リソースとCRDリソースの両方をサポートします。
wenhuwang/mcp-k8s-eye 🏎️ ☁️/🏠 - Kubernetes 管理用の MCP サーバー、クラスターとアプリケーションの健全性を分析します
👨‍💻コード実行
コード実行サーバー。LLM が安全な環境でコードを実行できるようにします（コーディングエージェントなど）。

alfonsograziano/node-code-sandbox-mcp 📇 🏠 – オンザフライの npm 依存関係のインストールとクリーンなティアダウンにより、JavaScript スニペットを実行するための分離された Docker ベースのサンドボックスを起動する Node.js MCP サーバー
alvii147/piston-mcp 🐍 ☁️ 🐧 🍎 🪟 - LLM が Piston リモート コード実行エンジンを介してコードを実行できるようにする MCP サーバー。ゼロ構成のuvセットアップとすぐに使用できる Claude Desktop 構成例が用意されています。
ckanthony/openapi-mcp 🏎️ ☁️ - OpenAPI-MCP: AI エージェントが既存の API ドキュメントを使用して任意の API にアクセスできるようにする Docker 化された MCP サーバー。
dagger/container-use 🏎️ 🏠 🐧 🍎 🪟 - コーディングエージェント用のコンテナ化された環境。複数のエージェントが独立した動作をし、新しいコンテナとgitブランチに分離されます。競合がなく、多くの実験が可能です。完全な実行履歴、エージェント環境へのターミナルアクセス、gitワークフロー。あらゆるエージェント/モデル/インフラスタックに対応。
gwbischof/outsource-mcp 🐍 ☁️ - AIアシスタントに独自のAIアシスタントを追加しましょう。例えば、「OpenAIに犬の画像を生成してもらえますか？」といった具合です。
hileamlakB/PRIMS 🐍 🏠 – ユーザーが送信したコードを分離された環境で実行する Python ランタイム インタープリター MCP サーバー。
ouvreboite/openapi-to-mcp #️⃣ ☁️ - OpenAPI仕様を使用してあらゆるAPIにアクセスできる軽量MCPサーバー。OAuth2と完全なJSONスキーマパラメータとリクエストボディをサポートしています。
pydantic/pydantic-ai/mcp-run-python 🐍 🏠 - MCP ツール呼び出しを介して安全なサンドボックスで Python コードを実行します
r33drichards/mcp-js 🦀 🏠 🐧 🍎 - v8を使用してコードを分離し、AI生成のJavaScriptをローカルで安心して実行できるJavaScriptコード実行サンドボックス。永続セッションのヒープスナップショットをサポートします。
yepcode/mcp-server-js 🎖️ 📇 ☁️ - LLM で生成されたコードを安全でスケーラブルなサンドボックス環境で実行し、JavaScript または Python を使用して独自の MCP ツールを作成します。NPM および PyPI パッケージを完全にサポートします。
🤖コーディングエージェント
LLM がコードを読み取り、編集、実行し、一般的なプログラミング タスクを完全に自律的に解決できるようにする完全なコーディング エージェント。

agentic-mcp-tools/owlex 🐍 🏠 🍎 🪟 🐧 - AI 評議会サーバー: 審議ラウンドと並行して CLI エージェント (Claude Code、Codex、Gemini、OpenCode) にクエリを実行します
alpadalar/netops-mcp 🐍 🏠 - 包括的なDevOpsおよびネットワーキングMCPサーバー。必須のインフラストラクチャツールへの標準化されたアクセスを提供します。ネットワーク監視、システム診断、自動化ワークフロー、AIを活用した運用分析によるインフラストラクチャ管理などの機能を備えています。
askbudi/roundtable 🐍 🏠 - インテリジェントな自動検出と標準化されたインターフェースを通じて、複数のAIコーディングアシスタント（Claude Code、Cursor、Codex）を統合する、ゼロコンフィギュレーションのMCPサーバー。自律エージェント開発と複数AI連携ワ​​ークフローに不可欠なインフラストラクチャです。
automateyournetwork/pyATS_MCP - ネットワーク デバイスとの構造化されたモデル駆動型の対話を可能にする Cisco pyATS サーバー。
aybelatchane/mcp-server-terminal 🦀 🏠 🍎 🪟 🐧 - ターミナル用の Playwright - 要素検出を備えた構造化されたターミナル状態ツリー表現を通じて、TUI/CLI アプリケーションと対話します。
aymericzip/intlayer 📇 ☁️ 🏠 - Intlayer i18n / CMS ツール用の AI 搭載アシスタンスで IDE を強化する MCP サーバー: スマート CLI アクセス、ドキュメントへのアクセス。
blakerouse/ssh-mcp 🏎️ 🏠 🍎 🪟 🐧 - LinuxおよびWindowsサーバー向けのSSH制御を公開するMCPサーバー。長時間実行コマンドや、複数のホストで同時にコマンドを実行できます。
doggybee/mcp-server-leetcode 📇 ☁️ - AIモデルがLeetCodeの問題を検索、取得、解決できるようにするMCPサーバー。メタデータフィルタリング、ユーザープロファイル、提出物、コンテストデータへのアクセスをサポートします。
eirikb/any-cli-mcp-server 📇 🏠 - あらゆるCLIツールをMCPサーバーに変換するユニバーサルMCPサーバー。--help出力を持つあらゆるCLIで動作し、パフォーマンス向上のためのキャッシュをサポートします。
ezyang/codemcp 🐍 🏠 - 基本的な読み取り、書き込み、およびコマンドラインツールを備えたコーディングエージェント。
elhamid/llm-council 🐍 🏠 - 匿名ピアレビューによるマルチLLM審議。3段階の審議会を実施します：並列回答 → 匿名ランキング → 統合。Andrej KarpathyのLLM Councilのコンセプトに基づいています。
ferrislucas/iterm-mcp 🖥️ 🛠️ 💬 - iTermへのアクセスを提供するモデルコンテキストプロトコルサーバー。コマンドを実行したり、iTermターミナルに表示されている内容について質問したりできます。
g0t4/mcp-server-commandsrun_command 📇 🏠 -およびツールを使用して任意のコマンドを実行しますrun_script。
gabrielmaialva33/winx-code-agent 🦀 🏠 - コードエージェント用の WCGW の高性能 Rust 再実装。MCP を介して LLM にシェル実行と高度なファイル管理機能を提供します。
irskep/persistproc 🐍 🏠 - MCPサーバー + コマンドラインツール。エージェントがWebサーバーなどの長時間実行プロセスを確認・制御できます。起動、停止、再起動、ログの読み取りが可能です。
jinzcdev/leetcode-mcp-server 📇 ☁️ - LeetCodeleetcode.comのプログラミング問題、解答、提出物、公開データへの自動アクセスを可能にする MCP サーバー。ユーザー固有の機能 (メモなど) のオプションの認証を備え、 (グローバル) サイトと(中国) サイトの両方をサポートしますleetcode.cn。
juehang/vscode-mcp-server 📇 🏠 - Claude などの AI が VS Code ワークスペース内のディレクトリ構造を読み取り、リンターと言語サーバーによって検出された問題を確認し、コードファイルを読み取って編集できるようにする MCP サーバー。
louis030195/terminator-mcp-agent 🦀 📇 🏠 🍎 🪟 🐧 - アクセシビリティAPIを使用したデスクトップGUI自動化。ビジョンモデルやスクリーンショットなしで、Windows、macOS、Linuxアプリケーションを制御できます。ワークフロー記録、構造化データ抽出、ブラウザDOM検査をサポートします。
maxim-saplin/mcp_safe_local_python_executor - HF Smolagents に基づく安全な Python インタープリタLocalPythonExecutor
micl2e2/code-to-tree 🌊 🏠 📟 🐧 🪟 🍎 - 言語に関係なく、ソースコードを AST に変換する単一バイナリ MCP サーバー。
misiektoja/kill-process-mcp 🐍 🏠 🍎 🪟 🐧 - 自然言語クエリを介して OS プロセスを一覧表示および終了する
MladenSU/cli-mcp-server 🐍 🏠 - 安全な実行とカスタマイズ可能なセキュリティポリシーを備えたコマンドラインインターフェース
nesquikm/mcp-rubber-duck 📇 🏠 ☁️ - 複数の OpenAI 互換 LLM にブリッジする MCP サーバー - さまざまな AI「アヒル」に問題を説明してさまざまな視点を得るための AI ラバーダック デバッグ パネル
nihalxkumar/arch-mcp 🐍 🏠 🐧 - Arch Linux MCP サーバーは、Arch Wiki、AUR、および公式リポジトリからなる Arch Linux エコシステムに接続し、Arch および非 Arch システムで AI を活用した Arch Linux の利用を可能にします。Arch Wiki と AUR の検索、パッケージ情報の取得、アップデートの確認、パッケージの安全なインストール、PKGBUILD の解析などの機能を備えています。
ooples/mcp-console-automation 📇 🏠 🍎 🪟 🐧 - AI駆動型コンソール自動化と監視のための、本番環境対応のMCPサーバー。セッション管理、SSH、テスト、監視、バックグラウンドジョブのための40種類のツールを搭載。ターミナルアプリケーション用のPlaywrightのようなツールです。
oraios/serena 🐍 🏠 - 言語サーバーを使用したシンボリックコード操作を利用する、フル機能のコーディングエージェント。
OthmaneBlial/term_mcp_deepseek 🐍 🏠 - ターミナル用のDeepSeek MCP風サーバー
pdavis68/RepoMapper 🐧 🪟 🍎 - リポジトリ内のチャット関連ファイルとその関数プロトタイプ、関連ファイルを関連度順に動的にマップするMCPサーバー（およびコマンドラインツール）。Aider.chatの「Repo Map」機能に基づいています。
religa/multi-mcp 🐍 🍎 🪟 🐧 - ChatGPT、Claude、Geminiを使用した並列マルチモデルコードレビュー、セキュリティ分析、AIに関する議論。比較、コンセンサス、OWASP Top 10セキュリティチェックのために複数のLLMをオーケストレーションします。
rinadelph/Agent-MCP 🐍 🏠 - タスク管理、共有コンテキスト、RAG 機能を備えた、協調的な AI コラボレーションのための MCP を使用してマルチエージェント システムを作成するためのフレームワーク。
shashankss1205/codegraphcontext 🐍 🏠 🍎 🪟 🐧 ローカル コードをグラフ データベースにインデックス付けし、人間向けのグラフィカルなコード視覚化を使用して AI アシスタントにコンテキストを提供する MCP サーバー。
sim-xia/blind-auditor 🐍 🏠 🍎 🪟 🐧 - プロンプトインジェクション、独立した自己聴取、コンテキスト分離を使用して、AI に生成メッセージの自己修正を強制するゼロコストの MCP サーバー。
sim-xia/skill-cortex-server 🐍 🏠 🍎 🪟 🐧 - すべての IDE/CLI が Claude Code Skills 機能にアクセスできるようにする MCP サーバー。
sonirico/mcp-shell - 🏎️ 🏠 🍎 🪟 🐧 AI に手を貸しましょう。Docker などの分離された環境で、シェル コマンドを安全かつ監査可能に、オンデマンドで実行するための MCP サーバーです。
stippi/code-assistant 🦀 🏠 - 基本的なリスト、読み取り、ファイル内の置換、書き込み、コマンド実行、Web検索ツールを備えたコーディングエージェント。複数のプロジェクトを同時にサポートします。
SunflowersLwtech/mcp_creator_growth 🐍 🏠 🍎 🪟 🐧 - AIコーディングアシスタント向けのインテリジェント学習サイドカー。インタラクティブなブロッキングクイズを通じてAIが生成したコード変更から開発者が学習できるよう支援し、サイレントRAGツールを使用してエージェントにプロジェクト固有の永続的なデバッグメモリを提供します。56%のトークン最適化と多言語サポートを備えています。
tiianhk/MaxMSP-MCP-Server 🐍 🏠 🎵 🎥 - 音楽とマルチメディア向けのビジュアルプログラミング言語である Max (Max/MSP/Jitter) のコーディングエージェント。
tufantunc/ssh-mcp 📇 🏠 🐧 🪟 - MCP（モデルコンテキストプロトコル）を介してLinuxおよびWindowsサーバーのSSH制御を公開するMCPサーバー。パスワードまたはSSHキー認証を使用して、リモートシェルコマンドを安全に実行します。
tumf/mcp-shell-server - モデルコンテキストプロトコル (MCP) を実装したセキュアシェルコマンド実行サーバー
VertexStudio/developer 🦀 🏠 🍎 🪟 🐧 - ファイル編集、シェルコマンド実行、スクリーンキャプチャ機能を備えた包括的な開発者ツール
wende/cicada 🐍 🏠 🍎 🪟 🐧 - Elixir のコードインテリジェンス: ツリーシッター AST 解析によるモジュール検索、関数追跡、PR 属性
wonderwhy-er/DesktopCommanderMCP 📇 🏠 🍎 🪟 🐧 - プログラムを管理/実行し、コードとテキスト ファイルの読み取り/書き込み/検索/編集ができるスイスアーミーナイフ。
x51xxx/codex-mcp-tool 📇 ☁️ - IDE または AI アシスタントを Codex CLI に接続し、複数のモデル (gpt-5-codex、o3、codex-1) をサポートするコード分析と編集を行う MCP サーバー
x51xxx/copilot-mcp-server 📇 ☁️ - IDE または AI アシスタントを GitHub Copilot CLI に接続してコード分析、レビュー、バッチ処理を行う MCP サーバー
🖥️コマンドライン
コマンドを実行し、出力をキャプチャし、シェルやコマンドライン ツールと対話します。

danmartuszewski/hop 🏎️ 🖥️ - リモート ホスト上でコマンドを検出、検索、実行するための、TUI ダッシュボードと MCP サーバーを備えた高速 SSH 接続マネージャー。
💬コミュニケーション
メッセージ管理とチャネル操作のためのコミュニケーションプラットフォームとの統合。AIモデルとチームコミュニケーションツールの連携を可能にします。

AbdelStark/nostr-mcp ☁️ - Nostr と対話したり、メモを投稿したりできる Nostr MCP サーバー。
adhikasp/mcp-twikit 🐍 ☁️ - Twitterの検索とタイムラインを操作する
agentmail-toolkit/mcp 🐍 💬 - メールの送受信やアクションを実行するための受信トレイをリアルタイムで作成できるMCPサーバーです。私たちはメールのためのAIエージェントではなく、AIエージェントのためのメールです。
areweai/tsgram-mcp - TSgram: スマートフォンのTypeScriptでTelegram + Claudeのローカルワークスペースにアクセス。外出先でもコードを読んだり、書いたり、バイブレーションを楽しんだりできます。
arpitbatra123/mcp-googletasks 📇 ☁️ - Google Tasks API とインターフェースする MCP サーバー
Cactusinhand/mcp_server_notify 🐍 🏠 - エージェントのタスクが完了すると、サウンド効果付きのデスクトップ通知を送信する MCP サーバー。
carterlasalle/mac_messages_mcp 🏠 🍎 🚀 - モデルコンテキストプロトコル（MCP）を介してiMessageデータベースと安全にインターフェースするMCPサーバー。LLMによるiMessageの会話のクエリと分析を可能にします。堅牢な電話番号検証、添付ファイルの処理、連絡先管理、グループチャットの処理、そしてメッセージの送受信の完全なサポートが含まれています。
chaindead/telegram-mcp 🏎️ 🏠 - ユーザーデータへのアクセス、ダイアログ（チャット、チャンネル、グループ）の管理、メッセージの取得、既読ステータスの処理のためのTelegram API統合
chigwell/telegram-mcp 🐍 🏠 - ユーザーデータへのアクセス、ダイアログ（チャット、チャンネル、グループ）の管理、メッセージの取得、メッセージの送信、既読ステータスの処理を行うための Telegram API 統合。
codefuturist/email-mcp 📇 ☁️ 🍎 🪟 🐧 - 複数のアカウント間でメールの閲覧、検索、送信、スケジュール設定、管理を行うための42種類のツールを備えたIMAP/SMTPメールMCPサーバー。IMAP IDLEプッシュ、AIトリアージ、デスクトップ通知をサポートし、Gmail、Outlook、iCloudなどのプロバイダーを自動検出します。
conarti/mattermost-mcp 📇 ☁️ - Mattermost API用のMCPサーバー。チャンネルの一覧表示、メッセージの閲覧・投稿、スレッドとリアクションの管理、トピックの監視が可能です。CLI引数、環境変数、または設定ファイルによる柔軟な設定をサポートします。
Danielpeter-99/calcom-mcp 🐍 🏠 - Calcom用のMCPサーバー。イベントの種類を管理し、予約を作成し、LLMを介してCal.comのスケジュールデータにアクセスします。
discourse/discourse-mcp 🎖️ 💎 ☁️ 🏠 💬 🍎 🪟 🐧 - フォーラム統合のための公式Discourse MCPサーバー。トピックの検索、投稿の閲覧、カテゴリとタグの管理、ユーザーの発見、Discourseコミュニティとの交流が可能です。
elie222/inbox-zero 🐍 ☁️ - Inbox Zero 用の MCP サーバー。Gmail に、返信やフォローアップが必要なメールを見つける機能などを追加します。
FastAlertNow/mcp-server 🎖️ 📇 ☁️ - FastAlert の公式 Model Context Protocol (MCP) サーバー。このサーバーにより、AI エージェント (Claude、ChatGPT、Cursor など) がチャネルのリストを取得し、FastAlert API を介して直接通知を送信できるようになります。
gerkensm/callcenter.js-mcp 📇 ☁️ - VoIP/SIP と OpenAI の Realtime API を使用して電話をかけ、トランスクリプトを観察するための MCP サーバー。
gitmotion/ntfy-me-mcp 📇 ☁️ 🏠 - AI エージェントからセルフホスト型 ntfy サーバーに ntfy 通知を送信/取得するための ntfy MCP サーバー 📤 (安全なトークン認証などをサポート - npx または docker で使用!)
gotoolkits/wecombot 🚀 ☁️ - WeCom グループ ロボットにさまざまな種類のメッセージを送信する MCP サーバー アプリケーション。
hannesrudolph/imessage-query-fastmcp-mcp-server 🐍 🏠 🍎 - モデルコンテキストプロトコル (MCP) を介して iMessage データベースへの安全なアクセスを提供する MCP サーバー。適切な電話番号検証と添付ファイル処理を使用して、LLM が iMessage の会話をクエリおよび分析できるようにします。
i-am-bee/acp-mcp 🐍 💬 - ACPエコシステムへのアダプタとして機能するMCPサーバー。ACPエージェントをMCPクライアントにシームレスに公開し、2つのプロトコル間の通信ギャップを埋めます。
InditexTech/mcp-teams-server 🐍 ☁️ - Microsoft Teams メッセージング (読み取り、投稿、メンション、メンバーとスレッドの一覧表示) を統合する MCP サーバー
Infobip/mcp 🎖️ ☁️ - Infobipグローバルクラウドコミュニケーションプラットフォームを統合するための公式Infobip MCPサーバー。AIエージェントにコミュニケーション能力を付与し、SMSやRCSメッセージの送受信、WhatsAppやViberとの連携、コミュニケーションワークフローの自動化、顧客データの管理など、すべてを本番環境対応の環境で実現します。
jagan-shanmugam/mattermost-mcp-host 🐍 🏠 - Mattermostのチーム、チャンネル、メッセージへのアクセスを提供するMCPサーバーとMCPホスト。MCPホストはMattermostにボットとして統合されており、設定可能なMCPサーバーへのアクセスを提供します。
jaipandya/producthunt-mcp-server 🐍 🏠 - Product Hunt用のMCPサーバー。トレンドの投稿、コメント、コレクション、ユーザーなどと交流できます。
jaspertvdm/mcp-server-rabel 🐍 ☁️ 🏠 - I-PollプロトコルとAInternetを介したAI間メッセージング。エージェントが.aintドメイン、セマンティックメッセージング、信頼ベースのルーティングを使用して通信できるようにします。
joinly-ai/joinly 🐍☁️ - ブラウザベースの会議プラットフォーム（Zoom、Teams、Google Meet）と連携するためのMCPサーバー。AIエージェントがオンライン会議にボットを送信したり、ライブトランスクリプトを収集したり、テキストを読み上げたり、会議チャットでメッセージを送信したりできるようにします。
jtalk22/slack-mcp-server 📇 ☁️ 🏠 🍎 🪟 🐧 - Claude のための完全な Slack コンテキスト - DM、チャンネル、スレッド、検索。OAuth アプリも管理者の承認も不要。11--setup個のツールと自動更新。
keturiosakys/bluesky-context-server 📇 ☁️ - クエリとインタラクションのための Bluesky インスタンス統合
khan2a/telephony-mcp-server 🐍 💬 - 音声テキスト変換と音声認識機能を使用して音声通話を自動化し、通話内容を要約するMCPテレフォニーサーバー。SMSの送受信、ボイスメールの検出、Vonage APIとの統合により、高度なテレフォニーワークフローを実現します。
korotovsky/slack-mcp-server 📇 ☁️ - Slack ワークスペース向けの最も強力な MCP サーバー。
lharries/whatsapp-mcp 🐍 🏎️ - 個人の WhatsApp メッセージや連絡先を検索したり、個人やグループにメッセージを送信したりするための MCP サーバー
line/line-bot-mcp-server 🎖 📇 ☁️ - LINE公式アカウント連携用MCPサーバー
Leximo-AI/leximo-ai-call-assistant-mcp-server 📇 ☁️ - あなたに代わって AI を活用した電話をかけます。予約、予定のスケジュール、通話記録の表示などを行います。
madbonez/caldav-mcp 🐍 ☁️ - CalDAVプロトコル統合のためのユニバーサルMCPサーバー。Yandexカレンダー、Googleカレンダー（CalDAV経由）、Nextcloud、ownCloud、Apple iCloudなど、CalDAV対応のあらゆるカレンダーサーバーで動作します。繰り返し、カテゴリ、優先度、参加者、リマインダーなどの設定によるイベント作成、イベントの検索、UIDによるイベント取得をサポートします。
OverQuotaAI/chatterboxio-mcp-server 📇 ☁️ - ChatterBox.io の MCP サーバー実装。AI エージェントがオンライン会議 (Zoom、Google Meet) にボットを送信し、トランスクリプトと録音を取得できるようにします。
PhononX/cv-mcp-server 🎖️ 📇 🏠 ☁️ 🍎 🪟 🐧 - AIエージェントをCarbon Voiceに接続するMCPサーバー。Carbon Voiceで音声メッセージ、会話、ダイレクトメッセージ、フォルダー、ボイスメモ、AIアクションなどを作成、管理、操作できます。
saseq/discord-mcp ☕ 📇 🏠 💬 - Discord 統合用の MCP サーバー。AI アシスタントが Discord とシームレスに連携できるようにします。強力な自動化機能で Discord エクスペリエンスを強化します。
sawa-zen/vrchat-mcp - 📇 🏠 VRChat APIと連携するためのMCPサーバーです。VRChat内のフレンド、ワールド、アバターなどの情報を取得できます。
softeria/ms-365-mcp-server 📇 ☁️ - Graph API を使用して Microsoft Office および Microsoft 365 スイート全体 (Outlook、メール、ファイル、Excel、カレンダーを含む) に接続する MCP サーバー
teddyzxcv/ntfy-mcp - ntfyを使用して電話に通知を送信して情報を提供するMCPサーバー
trycourier/courier-mcp 🎖️ 💬 ☁️ 🛠️ 📇 🤖 - AI コーディングスペースを離れることなく、製品にマルチチャネル通知を組み込み、メッセージを送信し、リストを更新し、自動化を呼び出します。
userad/didlogic_mcp 🐍 ☁️ - DIDLogic用の MCP サーバー。SIP エンドポイント、番号、宛先を管理する機能を追加します。
wyattjoh/imessage-mcp 📇 🏠 🍎 - macOS から iMessage データを読み取るためのモデルコンテキストプロトコル サーバー。
wyattjoh/jmap-mcp 📇 ☁️ - JMAP (JSON Meta Application Protocol) メールサーバーと連携するためのツールを提供する Model Context Protocol (MCP) サーバー。Deno で構築され、jmap-jam クライアントライブラリを使用しています。
YCloud-Developers/ycloud-whatsapp-mcp-server 📇 🏠 - YCloud による WhatsApp Business プラットフォーム用の MCP サーバー。
zcaceres/gtasks-mcp 📇 ☁️ - Google Tasks を管理するための MCP サーバー
ztxtxwd/open-feishu-mcp-server 📇 ☁️ 🏠 - Feishu OAuth 認証が組み込まれた Model Context Protocol (MCP) サーバー。リモート接続をサポートし、ブロック作成、コンテンツ更新、高度な機能などの包括的な Feishu ドキュメント管理ツールを提供します。
👤顧客データプラットフォーム
顧客データプラットフォーム内の顧客プロファイルへのアクセスを提供します

antv/mcp-server-chart 🎖️ 📇 ☁️ - AntVを使用して視覚的なチャートを生成するためのモデルコンテキストプロトコルサーバー。
hustcc/mcp-echarts 📇 🏠 - AI MCP を備えたApache EChartsを使用して視覚的なチャートを動的に生成します。
hustcc/mcp-mermaid 📇 🏠 - AI MCP を使用して、マーメイドダイアグラムとチャートを動的に生成します。
iaptic/mcp-server-iaptic 🎖️ 📇 ☁️ - iapticに接続して、顧客の購入、トランザクション データ、アプリの収益統計について問い合わせます。
OpenDataMCP/OpenDataMCP 🐍 ☁️ - モデルコンテキストプロトコルを使用して、任意のオープンデータを任意の LLM に接続します。
QuackbackIO/quackback 📇 ☁️ - MCPサーバーを内蔵したオープンソースの顧客フィードバックプラットフォーム。エージェントはフィードバックの検索、投稿のトリアージ、ステータスの更新、投稿の作成とコメント、投票、ロードマップの管理、重複のマージ、変更履歴の公開を行うことができます。
sergehuber/inoyu-mcp-unomi-server 📇 ☁️ - Apache Unomi CDP サーバー上のプロファイルにアクセスして更新するための MCP サーバー。
tinybirdco/mcp-tinybird 🐍 ☁️ - 任意の MCP クライアントから Tinybird Workspace と対話するための MCP サーバー。
🗄️データベース
スキーマ検査機能による安全なデータベースアクセス。読み取り専用アクセスを含む設定可能なセキュリティ制御により、データのクエリと分析を可能にします。

Aiven-Open/mcp-aiven - 🐍 ☁️ 🎖️ - Aiven プロジェクトをナビゲートし、PostgreSQL®、Apache Kafka®、ClickHouse®、OpenSearch® サービスと対話します
alexanderzuev/supabase-mcp-server - SQLクエリ実行とデータベース探索ツールをサポートするSupabase MCPサーバー
aliyun/alibabacloud-tablestore-mcp-server ☕ 🐍 ☁️ - Tablestore の MCP サービス。機能には、ドキュメントの追加、ベクトルとスカラーに基づくドキュメントのセマンティック検索、RAG フレンドリー、サーバーレスなどがあります。
amineelkouhen/mcp-cockroachdb 🐍 ☁️ - CockroachDBでデータを管理、監視、およびクエリするためのモデルコンテキストプロトコルサーバー。
benborla29/mcp-server-mysql ☁️ 🏠 - 設定可能なアクセス制御とスキーマ検査を備えた NodeJS での MySQL データベース統合
bram2w/baserow - テーブル検索、リスト、行の作成、読み取り、更新、削除機能を備えた Baserow データベース統合。
c4pt0r/mcp-server-tidb 🐍 ☁️ - スキーマ検査とクエリ機能を備えた TiDB データベース統合
Canner/wren-engine 🐍 🦀 🏠 - モデルコンテキストプロトコル (MCP) クライアントと AI エージェント向けのセマンティックエンジン
centralmind/gateway 🏎️ 🏠 🍎 🪟 - データベーススキーマとデータに基づいてAPIを自動生成するMCPおよびMCP SSEサーバー。PostgreSQL、Clickhouse、MySQL、Snowflake、BigQuery、Supabaseに対応しています。
ChristianHinge/dicom-mcp 🐍 ☁️ 🏠 - PACS やその他の DICOM 準拠システムから医用画像やレポートを照会、読み取り、移動するための DICOM 統合。
chroma-core/chroma-mcp 🎖️ 🐍 ☁️ 🏠 - 取得機能のためにローカルおよびクラウドの Chroma インスタンスにアクセスするための Chroma MCP サーバー
ClickHouse/mcp-clickhouse 🐍 ☁️ - スキーマ検査とクエリ機能を備えた ClickHouse データベース統合
confluentinc/mcp-confluent 🐍 ☁️ - Confluent Kafka および Confluent Cloud REST API と対話するための Confluent 統合。
Couchbase-Ecosystem/mcp-server-couchbase 🎖️ 🐍 ☁️ 🏠 - Couchbase MCP サーバーは、ドキュメント操作、SQL++ クエリ、自然言語データ分析のために、Capella クラウドと自己管理型クラスターの両方への統一されたアクセスを提供します。
cr7258/elasticsearch-mcp-server 🐍 🏠 - Elasticsearch との連携機能を提供する MCP サーバーの実装
crystaldba/postgres-mcp 🐍 🏠 - パフォーマンス分析、チューニング、ヘルスチェック用のツールを備えた、Postgres の開発と運用のためのオールインワン MCP サーバー
Dataring-engineering/mcp-server-trino 🐍 ☁️ - Trino クラスターからデータを照会およびアクセスするための Trino MCP サーバー。
davewind/mysql-mcp-server 🏎️ 🏠 A – カーソルおよび n8n 用のユーザーフレンドリーな読み取り専用 mysql mcp サーバー...
designcomputer/mysql_mcp_server 🐍 🏠 - 設定可能なアクセス制御、スキーマ検査、包括的なセキュリティガイドラインを備えた MySQL データベース統合
domdomegg/airtable-mcp-server 📇 🏠 - スキーマ検査、読み取りおよび書き込み機能を備えた Airtable データベース統合
edwinbernadus/nocodb-mcp-server 📇 ☁️ - Nocodb データベース統合、読み取りおよび書き込み機能
ergut/mcp-bigquery-server 📇 ☁️ - BigQuery データベースへの直接アクセスとクエリ機能を有効にする Google BigQuery 統合用のサーバー実装
f4ww4z/mcp-mysql-server 📇 🏠 - 安全な MySQL データベース操作を提供する Node.js ベースの MySQL データベース統合
ferrants/memvid-mcp-server 🐍 🏠 - ローカルで実行してmemvidストレージおよびセマンティック検索を操作できる Python ストリーミング可能な HTTP サーバー。
fireproof-storage/mcp-database-server 📇 ☁️ - マルチユーザー同期機能を備えた耐火台帳データベース
freema/mcp-gsheets 📇 ☁️ - 包括的な読み取り、書き込み、書式設定、およびシート管理機能を備えた Google Sheets API 統合用の MCP サーバー。
FreePeak/db-mcp-server 🏎️ 🏠 – Go言語で構築された高性能マルチデータベースMCPサーバー。MySQLとPostgreSQL（NoSQLも近日対応予定）をサポートします。クエリ実行、トランザクション管理、スキーマ探索、クエリ構築、パフォーマンス分析のためのツールが組み込まれており、シームレスなカーソル統合によりデータベースワークフローを強化します。
furey/mongodb-lens 📇 🏠 - MongoDB Lens: MongoDB データベース用のフル機能 MCP サーバー
gannonh/firebase-mcp 🔥 ⛅️ - Auth、Firestore、Storage などの Firebase サービス。
get-convex/convex-backend 📇 ☁️ - Convex データベース統合により、テーブルや関数をイントロスペクトし、1 回限りのクエリを実行します (ソース)
gigamori/mcp-run-sql-connectorx 🐍 ☁️ 🏠 🍎 🪟 🐧 - ConnectorX 経由で SQL を実行し、結果を CSV または Parquet ファイルにストリーミングする MCP サーバー。PostgreSQL、MariaDB、BigQuery、RedShift、MS SQL Server などをサポートします。
googleapis/genai-toolbox 🏎️ ☁️ - データベース用の簡単、高速、安全なツールに特化したオープンソースの MCP サーバー。
GreptimeTeam/greptimedb-mcp-server 🐍 🏠 - GreptimeDB をクエリするための MCP サーバー。
hannesrudolph/sqlite-explorer-fastmcp-mcp-server 🐍 🏠 - モデルコンテキストプロトコル（MCP）を介してSQLiteデータベースへの安全な読み取り専用アクセスを提供するMCPサーバー。このサーバーはFastMCPフレームワークを使用して構築されており、LLMは組み込みの安全機能とクエリ検証を使用してSQLiteデータベースを探索およびクエリできます。
henilcalagiya/google-sheets-mcp 🐍 🏠 - AI アシスタントの Google スプレッドシートへのゲートウェイ！MCP によるシームレスな Google スプレッドシート自動化のための 25 個の強力なツール。
hydrolix/mcp-hydrolix 🎖️ 🐍 ☁️ - LLM ベースのワークフローにスキーマ探索とクエリ機能を提供する Hydrolix 時系列データレイク統合。
idoru/influxdb-mcp-server 📇 ☁️ 🏠 - InfluxDB OSS API v2 に対してクエリを実行します。
InfluxData/influxdb3_mcp_server 🎖️ 📇 🏠 ☁️ - InfluxDB 3 Core/Enterprise/Cloud Dedicated の公式 MCP サーバー
isaacwasserman/mcp-snowflake-server 🐍 ☁️ - 読み取りおよび（オプションの）書き込み操作とインサイトトラッキングを実装したSnowflake統合
iunera/druid-mcp-server ☕ ☁️ 🏠 - Druid クラスターの管理と分析のための広範なツール、リソース、プロンプトを提供する、Apache Druid 用の包括的な MCP サーバー。
JaviMaligno/postgres_mcp 🐍 🏠 - クエリ、スキーマ探索、テーブル分析のための14個のツールを備えたPostgreSQL MCPサーバー。SQLインジェクション防止機能とデフォルトの読み取り専用設定を備えたセキュリティ重視の設計を採用しています。
JaviMaligno/postgres_mcp 🐍 🏠 - クエリ、スキーマ探索、テーブル分析のための14個のツールを備えたPostgreSQL MCPサーバー。SQLインジェクション防止機能とデフォルトの読み取り専用設定を備えたセキュリティ重視の設計を採用しています。
joshuarileydev/supabase-mcp-server - Supabase でプロジェクトや組織を管理および作成するための Supabase MCP サーバー
jovezhong/mcp-timeplus 🐍 ☁️ - Apache Kafka および Timeplus 用の MCP サーバー。Kafka トピックの一覧表示、Kafka メッセージのポーリング、Kafka データのローカル保存、Timeplus 経由の SQL によるストリーミングデータのクエリが可能です。
jparkerweb/mcp-sqlite 📇 🏠 - 包括的な SQLite データベース相互作用機能を提供するモデルコンテキストプロトコル (MCP) サーバー。
KashiwaByte/vikingdb-mcp-server 🐍 ☁️ - コレクションとインデックスの導入、ベクターストアと検索機能を備えた VikingDB 統合。
kiliczsh/mcp-mongo-server 📇 🏠 - MongoDB 用のモデルコンテキストプロトコルサーバー
ktanaka101/mcp-server-duckdb 🐍 🏠 - スキーマ検査とクエリ機能を備えた DuckDB データベース統合
LucasHild/mcp-server-bigquery 🐍 ☁️ - スキーマ検査とクエリ機能を備えた BigQuery データベース統合
memgraph/mcp-memgraph 🐍 🏠 - Memgraph MCP サーバー - Memgraph とスキーマ リソースに対してクエリを実行するツールが含まれています。
mbentham/SqlAugur #️⃣ 🏠 🪟 🐧 - AST ベースのクエリ検証、読み取り専用の安全性、スキーマ探索、ER 図の生成、および DBA ツールキット統合 (First Responder Kit、DarlingData、sp_WhoIsActive) を備えた SQL Server MCP サーバー。
modelcontextprotocol/server-postgres 📇 🏠 - スキーマ検査とクエリ機能を備えた PostgreSQL データベース統合
modelcontextprotocol/server-sqlite 🐍 🏠 - 組み込みの分析機能を備えた SQLite データベース操作
montumodi/mongodb-atlas-mcp-server 📇 ☁️ 🪟 🍎 🐧 - MongoDB Atlas APIへのアクセスを提供するモデルコンテキストプロトコル（MCP）です。このサーバーは、mongodb-atlas-api-clientMongoDB Atlasの機能をMCPツールを通じて公開するためのパッケージをラップします。
neo4j-contrib/mcp-neo4j 🐍 🏠 - Neo4j を使用したモデルコンテキストプロトコル (クエリの実行、ナレッジグラフメモリ、Neo4j Aura インスタンスの管理)
neondatabase/mcp-server-neon 📇 ☁️ — Neon Serverless Postgres を使用して Postgres データベースを作成および管理するための MCP サーバー
niledatabase/nile-mcp-server Nile の Postgres プラットフォーム用の MCP サーバー - LLM を使用して Postgres データベース、テナント、ユーザー、認証を管理およびクエリします
openlink/mcp-server-jdbc 🐍 🏠 - Java Database Connectivity (JDBC) プロトコルを介した汎用データベース管理システム (DBMS) 接続用の MCP サーバー
openlink/mcp-server-odbc 🐍 🏠 - Open Database Connectivity (ODBC) プロトコルを介した汎用データベース管理システム (DBMS) 接続用の MCP サーバー
openlink/mcp-server-sqlalchemy 🐍 🏠 - Python ODBC (pyodbc) を使用した SQLAlchemy 経由の汎用データベース管理システム (DBMS) 接続用の MCP サーバー
pab1it0/adx-mcp-server 🐍 ☁️ - Azure Data Explorer データベースのクエリと分析
pab1it0/prometheus-mcp-server 🐍 ☁️ - オープンソースの監視システムである Prometheus をクエリおよび分析します。
pgtuner_mcp 🐍🗄️ - AI を活用した PostgreSQL パフォーマンスチューニング機能を提供します。
pilat/mcp-datalink 📇 🏠 - パラメータ化されたクエリとスキーマ検査を備えた安全なデータベースアクセス（PostgreSQL、MySQL、SQLite）用のMCPサーバー
planetscale/mcp - PlanetScale CLI には、AI ツールが PlanetScale データベースに直接アクセスできるようにする MCP サーバーが含まれています。
prisma/mcp 📇 ☁️ 🏠 - LLM に Prisma Postgres データベースを管理する機能を提供します (例: 新しいデータベースの起動、移行またはクエリの実行)。
qdrant/mcp-server-qdrant 🐍 🏠 - Qdrant MCP サーバー
QuantGeekDev/mongo-mcp 📇 🏠 - LLM がデータベースと直接対話できるようにする MongoDB 統合。
quarkiverse/mcp-server-jdbc ☕ 🏠 - 任意の JDBC 互換データベースに接続し、クエリ、挿入、更新、削除などを実行します。
rashidazarang/airtable-mcp 🐍 ☁️ - AIツールをAirtableに直接接続します。自然言語を使用して、レコードのクエリ、作成、更新、削除が可能です。ベース管理、テーブル操作、スキーマ操作、レコードフィルタリング、標準化されたMCPインターフェースを介したデータ移行などの機能を備えています。
redis/mcp-redis 🐍 🏠 - Redis 公式 MCP サーバーは、Redis 内のデータを管理および検索するためのインターフェースを提供します。
runekaagaard/mcp-alchemy 🐍 🏠 - PostgreSQL、MySQL、MariaDB、SQLite、Oracle、MS SQL Serverなど、多数のデータベースをサポートするSQLAlchemyベースのユニバーサルデータベース統合。スキーマとリレーションシップの検査、大規模データセットの分析機能を備えています。
s2-streamstore/s2-sdk-typescript 🎖️ 📇 ☁️ - S2.dev サーバーレス ストリーム プラットフォームの公式 MCP サーバー。
schemacrawler/SchemaCrawler-MCP-Server-Usage 🎖️ ☕ – 任意のリレーショナル データベースに接続し、有効な SQL を取得して、特定の列プレフィックスの意味などの質問をすることができます。
SidneyBissoli/ibge-br-mcp 📇 ☁️ - ブラジル国勢調査局（IBGE）のデータサーバー。人口統計、地理、経済、統計に関する23のツールを備えています。地域区分、SIDRA表、国勢調査データ、人口予測、地理メッシュを網羅しています。
sirmews/mcp-pinecone 🐍 ☁️ - ベクトル検索機能を備えた Pinecone の統合
skysqlinc/skysql-mcp 🎖️ ☁️ - サーバーレスMariaDB Cloud DB MCPサーバー。SQLを起動、削除、実行し、DBレベルのAIエージェントと連携して正確なテキストツーSQLと会話を行うツール。
Snowflake-Labs/mcp 🐍 ☁️ - 公式 Snowflake-Labs が提供する Snowflake 用のオープンソース MCP サーバーは、Cortex エージェントのプロンプト、構造化データと非構造化データのクエリ、オブジェクト管理、SQL 実行、セマンティック ビュー クエリなどをサポートします。RBAC、きめ細かな CRUD 制御、およびすべての認証方法がサポートされています。
subnetmarco/pgmcp 🏎️ 🏠 - 自動ストリーミング、読み取り専用の安全性、およびユニバーサル データベース互換性を備えた自然言語の PostgreSQL クエリ。
supabase-community/supabase-mcp 🎖️ 📇 ☁️ - AI アシスタントを Supabase プロジェクトに直接接続し、テーブルの管理、構成の取得、データのクエリなどのタスクを実行できるようにする公式 Supabase MCP サーバー。
TheRaLabs/legion-mcp 🐍 🏠 PostgreSQL、Redshift、CockroachDB、MySQL、RDS MySQL、Microsoft SQL Server、BigQuery、Oracle DB、SQLite などの複数のデータベース タイプをサポートするユニバーサル データベース MCP サーバー。
tradercjz/dolphindb-mcp-server 🐍 ☁️ - スキーマ検査とクエリ機能を備えた TDolphinDB データベース統合
tuannvm/mcp-trino 🏎️ ☁️ - Trino 用の Model Context Protocol (MCP) サーバーの Go 実装
VictoriaMetrics-Community/mcp-victorialogs 🎖️ 🏎️ 🏠 - VictoriaLogs インスタンス APIとの包括的な統合と、ログの操作、VictoriaLogs インスタンスに関連するタスクの調査とデバッグに関するドキュメントを提供します。
weaviate/mcp-server-weaviate 🐍 📇 ☁️ - Weaviate コレクションにナレッジベースとして接続し、Weaviate をチャット メモリ ストアとして使用するための MCP サーバー。
wenb1n-dev/mysql_mcp_server_pro 🐍 🏠 - SSE、STDIO をサポート。MySQL の CRUD 機能に限定されず、データベース例外分析機能も含まれ、ロールに基づいてデータベース権限を制御し、開発者がカスタマイズしてツールを拡張しやすくします。
wenb1n-dev/SmartDB_MCP 🐍 🏠 - 複数のデータベースへの同時接続をサポートするユニバーサルデータベースMCPサーバー。データベース操作、ヘルス分析、SQL最適化などのツールを提供します。MySQL、PostgreSQL、SQL Server、MariaDB、Dameng、Oracleなどの主要なデータベースと互換性があります。ストリーミング可能なHTTP、SSE、STDIOをサポートし、OAuth 2.0を統合し、開発者による容易なカスタマイズと拡張性を実現するように設計されています。
wenerme/wener-mssql-mcp 📇 🏠 - スキーマ検査とクエリ機能を備えた MSSQL データベース統合
xexr/mcp-libsql 📇 🏠 ☁️ - 包括的なセキュリティと管理ツールを備えた、libSQL データベース用の実稼働対応 MCP サーバー。
XGenerationLab/xiyan_mcp_server 📇 ☁️ — テキストから SQL への LLM として XiyanSQL を活用し、自然言語クエリを使用してデータベースからデータを取得することをサポートする MCP サーバー。
xing5/mcp-google-sheets 🐍 ☁️ - Google Sheets を操作するためのモデルコンテキストプロトコルサーバー。このサーバーは、Google Sheets API を介してスプレッドシートを作成、読み取り、更新、管理するためのツールを提供します。
yannbrrd/simple_snowflake_mcp 🐍 ☁️ - 企業プロキシの背後で動作するシンプルなSnowflake MCPサーバー。読み取りと書き込み（オプション）操作が可能です。
ydb/ydb-mcp 🎖️ 🐍 ☁️ - YDBデータベースと対話するための MCP サーバー
yincongcyincong/VictoriaMetrics-mcp-server 🐍 🏠 - VictoriaMetrics データベースと対話するための MCP サーバー。
Zhwt/go-mcp-mysql 🏎️ 🏠 – 構成可能な読み取り専用モードとスキーマ検査を備えた、Golang で構築された、使いやすく依存性のない MySQL MCP サーバー。
zilliztech/mcp-server-milvus 🐍 🏠 ☁️ - Milvus / Zilliz 用の MCP サーバー。データベースとの対話が可能になります。
📊データプラットフォーム
データ統合、変換、パイプライン オーケストレーションのためのデータ プラットフォーム。

alkemiai/alkemi-mcp 📇 ☁️ - Alkemi.ai を介して Snowflake、Google BigQuery、および DataBricks データ製品の自然言語クエリを実行するための MCP サーバー。
avisangle/method-crm-mcp 🐍 ☁️ 🏠 🍎 🪟 🐧 - Method CRM API統合のための本番環境対応MCPサーバー。テーブル、ファイル、ユーザー、イベント、APIキー管理のための20種類の包括的なツールを備えています。レート制限、再試行ロジック、デュアルトランスポートサポート（stdio/HTTP）を備えています。
aywengo/kafka-schema-reg-mcp 🐍 ☁️ 🏠 🍎 🪟 🐧 - マルチレジストリ管理、スキーマ移行、およびエンタープライズ機能用の 48 個のツールを備えた包括的な Kafka スキーマ レジストリ MCP サーバー。
bruno-portfolio/agrobr-mcp 🐍 ☁️ - LLM 向けブラジルの農業データ - CEPEA、CONAB、IBGE、INPE、B3 を介した 19 の公開ソースからの価格、作物推定値、気候、森林伐採。
dbt-labs/dbt-mcp 🎖️ 🐍 🏠 ☁️ - dbt Core/Cloud CLI、プロジェクト メタデータ検出、モデル情報、およびセマンティック レイヤー クエリ機能との統合を提供する、dbt (データ ビルド ツール)の公式 MCP サーバー。
flowcore/mcp-flowcore-platform 🎖️ 📇 ☁️ 🏠 - Flowcore を操作してアクションを実行し、データを取り込み、データ コア内またはパブリック データ コア内のデータを分析、相互参照、活用します。これらはすべて人間の言語で行えます。
JordiNei/mcp-databricks-server 🐍 ☁️ - Databricks API に接続して、LLM が SQL クエリを実行し、ジョブを一覧表示し、ジョブのステータスを取得できるようにします。
jwaxman19/qlik-mcp 📇 ☁️ - 包括的な認証とレート制限のサポートにより、アプリケーションやシートのクエリ、ビジュアライゼーションからのデータの抽出を可能にする Qlik Cloud API 用の MCP サーバー。
keboola/keboola-mcp-server 🐍 - Keboola接続データプラットフォームと連携します。このサーバーは、KeboolaストレージAPIからのデータの一覧表示とアクセスのためのツールを提供します。
mattijsdp/dbt-docs-mcp 🐍 🏠 - dbt-core (OSS) ユーザー向けの MCP サーバー。公式 dbt MCP は dbt Cloud のみをサポートします。プロジェクトメタデータ、モデルおよび列レベルのリネージ、および dbt ドキュメントをサポートします。
meal-inc/bonnard-cli 📇 ☁️ - エージェントファーストのMCP対応セマンティックレイヤーを超高速にデプロイ。データを水のように扱いましょう。
Osseni94/keyneg-mcp 🐍 🏠 - 95 以上のラベル、キーワード抽出、AI エージェント向けのバッチ処理を備えたエンタープライズ グレードの感情分析
Osseni94/oyemi-mcp 🐍 🏠 - 145,000語以上の語彙集を用いた決定論的な意味的単語エンコーディングと価数/感情分析。実行時のNLP依存なしに、単語とコードのマッピング、意味的類似性、同義語/反意語の検索を提供します。
paracetamol951/caisse-enregistreuse-mcp-server 🏠 🐧 🍎 ☁️ - ビジネス オペレーション、販売記録、POS ソフトウェア、CRM を自動化または監視できます。
saikiyusuke/registep-mcp 📇 ☁️ - Airレジ、スマレジ、BASE EC連携のための67ツールを搭載したAI搭載POS・売上分析MCPサーバー。店舗管理、売上データ照会、AIチャット分析、天気予報連携機能などを提供します。
yashshingvi/databricks-genie-MCP 🐍 ☁️ - Databricks Genie API に接続するサーバー。LLM が自然言語で質問したり、SQL クエリを実行したり、Databricks 会話エージェントと対話したりできるようになります。
💻開発者ツール
開発ワークフローと環境管理を強化するツールと統合。

21st-dev/Magic-MCP - 最高の 21st.dev デザイン エンジニアからインスピレーションを得て、巧みに作られた UI コンポーネントを作成します。
a-25/ios-mcp-code-quality-server 📇 🏠 🍎 - iOSコード品質分析およびテスト自動化サーバー。包括的なXcodeテスト実行、SwiftLint統合、詳細な障害分析を提供します。CLIモードとMCPサーバーモードの両方で動作し、開発者による直接利用とAIアシスタントとの統合が可能です。
AaronVick/ECHO_RIFT_MCP 📇 ☁️ - EchoRift インフラストラクチャプリミティブ（BlockWire、CronSynth、Switchboard、Arbiter）用の MCP サーバー。EchoRift のエージェントインフラストラクチャを MCP ツールとして呼び出し可能にすることで、あらゆる MCP クライアントが EchoRift をネイティブ機能レイヤーのように扱えるようになります。
aashari/mcp-server-atlassian-bitbucket 📇 ☁️ - Atlassian Bitbucket Cloud との統合。AI システムがリポジトリ、プルリクエスト、ワークスペース、コードとリアルタイムでやり取りできるようになります。
aashari/mcp-server-atlassian-confluence 📇 ☁️ - Atlassian Confluence Cloud との統合。ADF から Markdown への自動変換により、AI システムが Confluence のスペース、ページ、コンテンツを操作できるようになります。
aashari/mcp-server-atlassian-jira 📇 ☁️ - Atlassian Jira Cloud との統合。AI システムが Jira プロジェクト、課題、コメント、および関連する開発情報とリアルタイムでやり取りできるようになります。
abrinsmead/mindpilot-mcp 📇 🏠 - ローカルにホストされたウェブアプリで、コード、アーキテクチャ、その他の概念をマーメイドダイアグラムとして視覚化します。エージェントに「これをダイアグラムで見せて」と頼むだけです。
admica/FileScopeMCP 🐍 📇 🦀 - コードベースを分析し、依存関係に基づいて重要なファイルを識別します。ダイアグラムと重要度スコアを生成し、AIアシスタントがコードベースを理解するのに役立ちます。
agent-hanju/char-index-mcp 🐍 🏠 ☁️ 🍎 🪟 🐧 - LLM 用の正確な文字レベルの文字列インデックス作成。位置ベースの操作を解決するために、正確な文字位置でテキストを検索、抽出、操作するためのツールを提供します。
akramIOT/MCP_AI_SOC_Sher 🐍 ☁️ 📇 - Text2SQL AI エージェントの動的な AI SOC セキュリティ脅威分析を実行する MCP サーバー。
aktsmm/skill-ninja-mcp-server 📇 🏠 🍎 🪟 🐧 - MCP向けAgent Skill Ninja：GitHubリポジトリからAIエージェントスキル（SKILL.mdファイル）を検索、インストール、管理します。ワークスペース分析機能によりパーソナライズされた推奨事項を提供し、140種類以上のインデックス付きスキルをサポートします。
alimo7amed93/webhook-tester-mcp 🐍 ☁️ – webhook-test.com とやり取りするための FastMCP ベースのサーバー。ユーザーは Claude を使用してローカルで Webhook を作成、取得、削除できます。
ambar/simctl-mcp 📇 🏠 🍎 iOS シミュレーター制御用の MCP サーバー実装。
api7/apisix-mcp 🎖️ 📇 🏠 Apache APISIX内のすべてのリソースのクエリと管理をサポートする MCP サーバー。
ArchAI-Labs/fastmcp-sonarqube-metrics 🐍 🏠 🪟 🐧 🍎 - メトリック (実際と履歴)、問題、ヘルス ステータスなどの SonarQube プロジェクトに関する情報を取得するための一連のツールを提供する Model Context Protocol (MCP) サーバー。
artmann/package-registry-mcp 🏠 📇 🍎 🪟 🐧 - NPM、Cargo、PyPi、NuGet パッケージに関する最新情報を検索および取得するための MCP サーバー。
arvindand/maven-tools-mcp ☕ ☁️ 🏠 🍎 🪟 🐧 - JVMビルドツール（Maven、Gradle、SBT、Mill）向けのUniversal Maven Central依存関係インテリジェンス。一括操作、バージョン比較、安定性フィルタリング、依存関係の年齢分析、リリースパターン、アップグレードガイダンスのためのContext7統合などの機能を備えています。
augmnt/augments-mcp-server 📇 ☁️ 🏠 - 90以上のフレームワークドキュメントソースにインテリジェントかつリアルタイムにアクセスし、Claude Codeを変革します。React、Next.js、Laravel、FastAPI、Tailwind CSSなどの最新のベストプラクティスに準拠した、正確で最新のコード生成を実現します。
automation-ai-labs/mcp-link 🏎️ 🏠 - あらゆる API を AI エージェントとシームレスに統合 (OpenAPI スキーマを使用)
avisangle/jenkins-mcp-server 🐍 🏠 🍎 🪟 🐧 - 多層キャッシュ、パイプライン監視、アーティファクト管理、バッチ操作を備えたエンタープライズグレードのJenkins CI/CD統合。ジョブ管理、ビルドステータス追跡、CSRF保護と2FAサポートを備えたキュー管理のための21個のMCPツールを備えています。
axliupore/mcp-code-runner 📇 🏠 - Docker 経由でローカルにコードを実行し、複数のプログラミング言語をサポートする MCP サーバー。
azer/react-analyzer-mcp 📇 🏠 - React コードをローカルで解析し、プロジェクト全体のドキュメント / llm.txt を一度に生成します
back1ply/agent-skill-loader 📇 🏠 - ファイルをコピーすることなく、Claude CodeのスキルをAIエージェントに動的にロードします。スキルをオンデマンドで発見、読み取り、インストールできます。
bbonnin/openapi-to-mcp ☕ 🏠 🍎 🪟 🐧 - あらゆるOpenAPI/Swagger仕様を、使用可能なMCPツールセットに自動変換するMCPサーバー。手動でツールを定義する場合とは異なり、このアプローチではSwagger仕様から直接ツールを自動生成するため、一貫性が確保され、メンテナンスの手間が軽減され、ツールと実際のAPI間の不一致を防ぐことができます。
bgauryy/octocode-mcp ☁️ 📇 🍎 🪟 🐧 - GitHub および NPM 領域全体でリアルタイムに高度な調査、分析、検出を可能にする AI 搭載開発者アシスタント。
bitrise-io/bitrise-mcp 🎖️ 🐍 ☁️ 🍎 🪟 🐧 -アプリ管理、ビルド操作、アーティファクト管理などを可能にする、Bitrise API用の MCP サーバー。
BrainGrid MCP 🎖️☁️ - BrainGrid MCP は、仕様を記述し、機能を計画し、コーディング ツールが確実に構築できるエンジニアリング グレードのタスクを作成する製品管理エージェントです。
BrunoKrugel/echo-mcp 🏎️ ☁️ 📟 🪟 🐧 🍎 - 既存の Echo Web フレームワーク API を MCP ツールとして自動的に公開する、構成不要の Go ライブラリ。
buildkite/buildkite-mcp-server 🎖️ 🏎️ 🏠 ☁️ 🍎 🪟 🐧 - Buildkite の公式 MCP サーバー。新しいパイプラインの作成、障害の診断と修正、ビルドのトリガー、ジョブキューの監視などを行います。
Chunkydotdev/bldbl-mcp 📇 ☁️ 🍎 🪟 🐧 - Buildable AI 搭載開発プラットフォームbldbl.devの公式 MCP サーバー。AI アシスタントがタスクを管理し、進捗状況を追跡し、プロジェクトのコンテキストを取得し、ソフトウェア プロジェクトで人間と共同作業できるようにします。
CircleCI/mcp-server-circleci 📇 ☁️ AI エージェントを有効にして、CircleCI からのビルドの失敗を修正します。
cjo4m06/mcp-shrimp-task-manager 📇 ☁️ 🏠 – 高度なタスクメモリ、自己反映、依存関係管理により、Cursor AI などのコーディングエージェントを強化するプログラミング重視のタスク管理システム。ShrimpTaskManager
ckanthony/gin-mcp 🏎️ ☁️ 📟 🪟 🐧 🍎 - 既存の Gin Web フレームワーク API を MCP ツールとして自動的に公開する、構成不要の Go ライブラリ。
ckreiling/mcp-server-docker 🐍 🏠 - Docker と統合して、コンテナー、イメージ、ボリューム、ネットワークを管理します。
ClaudeCodeNavi/claudecodenavi-mcp 📇 ☁️ - Claude Code ナレッジプラットフォーム＆マーケットプレイス MCP サーバー。ClaudeCodeNavi コミュニティから、スニペット、プロンプト、Q&A ソリューション、エラー修正、MCP サーバー構成を検索して共有できます。
CodeLogicIncEngineering/codelogic-mcp-server 🎖️ 🐍 ☁️ 🍎 🪟 🐧 - コード依存関係分析、アーキテクチャリスク分析、および影響評価ツールへのアクセスを提供する、CodeLogic の公式 MCP サーバー。
Comet-ML/Opik-MCP 🎖️ 📇 ☁️ 🏠 - 自然言語を使用して、Opik によってキャプチャされた LLM の可観測性、トレース、および監視データを探索します。
conan-io/conan-mcp 🎖️ 🐍 🏠 🍎 🪟 🐧 - Conan C/C++ パッケージマネージャーの公式 MCP サーバー。プロジェクトの作成、依存関係の管理、ライセンスのチェック、セキュリティ脆弱性のスキャンを行います。
ConfigCat/mcp-server 🎖️ 📇 ☁️ - ConfigCat機能フラグプラットフォームと連携するためのMCPサーバー。機能フラグ、構成、環境、製品、組織の管理をサポートします。
context-rot-detection 📇 🏠 - AIエージェントに自身の認知状態に関する自己認識を提供します。トークンの使用率、コンテキスト品質の低下、セッション疲労を監視します。モデル固有の劣化曲線に基づいて、ヘルススコア（0～100）と回復推奨事項を返します。
cqfn/aibolit-mcp-server ☕ - AIエージェントがリファクタリングのホットスポットを特定できるように支援し、AIが「コードを改善する」方法を理解できるように支援します
currents-dev/currents-mcp 🎖️ 📇 ☁️ AI エージェントを有効にして、Currentsに報告された Playwright テストの失敗を修正します。
Daghis/teamcity-mcp 📇 ☁️ 🍎 🪟 🐧 - JetBrains TeamCity用のMCPサーバー。ビルド、テスト、エージェント、CI/CDパイプライン管理用の87個のツールを備えています。デュアルモード操作（開発/フル）とランタイムモード切り替え機能を備えています。
dannote/figma-use 📇 🏠 - Figma の完全なコントロール: 図形、テキスト、コンポーネントの作成、スタイルの設定、自動レイアウト、変数、エクスポート。80 以上のツール。
davidan90/time-node-mcp 📇 🏠 - IANA タイムゾーン、タイムゾーン変換、夏時間の処理をサポートする、タイムゾーンを考慮した日付と時刻の操作。
davidlin2k/pox-mcp-server 🐍 🏠 - POX SDN コントローラー用の MCP サーバーは、ネットワーク制御および管理機能を提供します。
delano/postman-mcp-server 📇 ☁️ - Postman APIを操作する
deploy-mcp/deploy-mcp 📇 ☁️ 🏠 - ライブステータスバッジとデプロイメントモニタリングを備えた AI アシスタント向けのユニバーサルデプロイメントトラッカー
docker/hub-mcp 🎖️ 📇 ☁️ 🏠 - Docker Hub と対話するための公式 MCP サーバー。リポジトリ、ハブ検索、Docker Hardened Images へのアクセスを提供します。
dorukardahan/twitterapi-docs-mcp 📇 🏠 - AI アシスタントの TwitterAPI.io ドキュメントへのオフライン アクセス。52 個の API エンドポイント、ガイド、価格情報、および認証ドキュメント。
efremidze/swift-patterns-mcp 📇 🏠 🍎 🪟 🐧 - Sundell、SwiftLee、その他の信頼できるソースによる Swift のパターンや実際のコード例など、主要な iOS 開発者からの厳選された Swift および SwiftUI のベストプラクティスを提供する MCP サーバー。
endorhq/cli 📇 ☁️ 🏠 🪟 🐧 🍎 - Endor を使用すると、AI エージェントは MariaDB、Postgres、Redis、Memcached、Alpine、Valkey などのサービスを独立したサンドボックス内で実行できます。5 秒以内に起動する、事前構成済みのアプリケーションを入手できます。
ericbrown/project-context-mcp 🐍 🏠 -.context/フォルダー ファイルを MCP リソースとして公開し、Claude Code がメンションを介してプロジェクト ドキュメントに即座にアクセスできるようにします@。
etsd-tech/mcp-pointer 📇 🏠 🍎 🪟 🐧 - エージェントコーディングツール用のビジュアルDOM要素セレクター。Claude Code、Cursor、WindsurfなどのためのChrome拡張機能+MCPサーバーブリッジ。Option+クリックで要素をキャプチャします。
eyaltoledano/claude-task-master 📇 ☁️ 🏠 - AI駆動開発のためのAI搭載タスク管理システム。PRD解析、タスク拡張、マルチプロバイダーサポート（Claude、OpenAI、Gemini、Perplexity、xAI）、コンテキスト使用を最適化するための選択的なツール読み込みなどの機能を備えています。
flipt-io/mcp-server-flipt 📇 🏠 - AI アシスタントがFliptの機能フラグと対話できるようにします。
freema/mcp-design-system-extractor 📇 🏠 - Storybookデザインシステムからコンポーネント情報を抽出します。AIを活用したデザインシステム分析のために、HTML、スタイル、プロパティ、依存関係、テーマトークン、コンポーネントメタデータを提供します。
gitkraken/gk-cli 🎖️ 🏎️ 🏠 ☁️ 🍎 🪟 🐧 - GitKraken API を操作するための CLI。GitKraken gk mcpAPI だけでなく、Jira、GitHub、GitLab などもラップする MCP サーバー経由の通信が含まれています。ローカルツールとリモートサービスで動作します。
GLips/Figma-Context-MCP 📇 🏠 - コーディングエージェントに Figma データへの直接アクセスを提供し、ワンショットのデザイン実装を支援します。
gofireflyio/firefly-mcp 🎖️ 📇 ☁️ - Fireflyを使用してクラウド リソースを統合、検出、管理、コード化します。
gorosun/unified-diff-mcp 📇 🏠 - 美しい HTML/PNG 出力で統合 diff 比較を生成および視覚化し、ファイルシステムのドライラン統合のための横並びおよび行ごとの表示をサポートします
Govcraft/rust-docs-mcp-server 🦀 🏠 - セマンティック検索 (埋め込み) と LLM 要約を使用して、MCP ツールを介して特定の Rust クレートの最新のドキュメント コンテキストを LLM に提供します。
HainanZhao/mcp-gitlab-jira 📇 ☁️ 🏠 - GitLab および Jira 用の統合 MCP サーバー: AI エージェントを使用してプロジェクト、マージ リクエスト、ファイル、リリース、チケットを管理します。
haris-musa/excel-mcp-server 🐍 🏠 - ワークブックの作成、データ操作、書式設定、高度な機能 (グラフ、ピボット テーブル、数式) を提供する Excel 操作サーバー。
hechtcarmel/jetbrains-debugger-mcp-plugin ☕ 🏠 - MCP サーバーを公開し、AI コーディング アシスタントにデバッガーに対する完全なプログラム制御を提供する JetBrains IDE プラグイン。
hechtcarmel/jetbrains-index-mcp-plugin ☕ 🏠 - MCP サーバーを公開する JetBrains IDE プラグイン。AI コーディング アシスタントが IDE のインデックス作成およびリファクタリング機能 (名前の変更、安全な削除、参照の検索、階層の呼び出し、型の階層、診断など) を活用できるようになります。
higress-group/higress-ops-mcp-server 🐍 🏠 - Higressゲートウェイの構成と操作を管理するための包括的なツールを提供する MCP サーバー。
hijaz/postmancer 📇 🏠 - LLM が API コレクションを維持および使用できるようにすることで、Postman/Insomnia などの Rest クライアントを置き換える MCP サーバー。
hloiseaufcms/mcp-gopls 🏎️ 🏠 - Go の Language Server Protocol (gopls)と対話し、高度な Go コード分析機能のメリットを享受するための MCP サーバー。
hoklims/stacksfinder-mcp 📇 🏠 🍎 🪟 🐧 - 6次元スコアリングによる決定論的な技術スタック推奨。技術を分析・比較し、あらゆるプロジェクトタイプに最適なスタック提案を提供します。10個のツール（無料版4個、Pro版6個）。
hungthai1401/bruno-mcp 📇 🏠 - Bruno API クライアントと対話するための MCP サーバー。
hyperb1iss/droidmind 🐍 🏠 - MCP を介して AI で Android デバイスを制御し、包括的なセキュリティ フレームワークによるデバイス制御、デバッグ、システム分析、UI 自動化を可能にします。
Hypersequent/qasphere-mcp 🎖️ 📇 ☁️ - QA Sphereテスト管理システムとの統合により、LLM は AI 搭載 IDE から直接テストケースを検出、要約、操作できるようになります。
idosal/git-mcp 📇 ☁️ - gitmcp.ioは、ドキュメント作成のために任意のGitHubリポジトリまたはプロジェクトに接続できる汎用リモート MCP サーバーです。
IlyaGulya/gradle-mcp-server 🏠 - Gradle Tooling API を使用してプロジェクトを検査し、タスクを実行し、テストごとに結果レポートを作成してテストを実行する Gradle 統合
InditexTech/mcp-server-simulator-ios-idb 📇 🏠 🍎 - LLM が自然言語コマンドを通じて iOS シミュレーター (iPhone、iPad など) と対話できるようにするモデル コンテキスト プロトコル (MCP) サーバー。
InhiblabCore/mcp-image-compression 🐍 🏠 - さまざまな画像形式のローカル圧縮用の MCP サーバー。
InsForge/insforge-mcp 📇 ☁️ - AIエージェントによるフルスタックアプリケーションの構築と管理を可能にする、AIネイティブのバックエンド・アズ・ア・サービス（BaaS）プラットフォーム。認証、データベース（PostgreSQL）、ストレージ、関数を本番環境レベルのインフラストラクチャとして提供し、MVP開発時間を数週間から数時間に短縮します。
Inspizzz/jetbrains-datalore-mcp 🐍 ☁️ - Jetbrains Datalore プラットフォームのクラウド展開と連携するための MCP サーバー。Datalore API が完全に統合されています (実行、対話型実行、実行データの取得、ファイルの取得)
ios-simulator-mcp 📇 🏠 🍎 - iOSシミュレータと連携するためのModel Context Protocol（MCP）サーバー。このサーバーを使用すると、iOSシミュレータに関する情報の取得、UIインタラクションの制御、UI要素の検査など、iOSシミュレータと連携できます。
isaacphi/mcp-language-server 🏎️ 🏠 - MCP 言語サーバーは、定義の取得、参照、名前の変更、診断などのセマンティック ツールへのアクセスを提供することで、MCP 対応クライアントがコードベースをより簡単にナビゲートできるようにします。
IvanAmador/vercel-ai-docs-mcp 📇 🏠 - Vercel AI SDK ドキュメントに対して AI を活用した検索およびクエリ機能を提供するモデル コンテキスト プロトコル (MCP) サーバー。
j4c0bs/mcp-server-sql-analyzer 🐍 - SQLGlotを使用して SQL 分析、リンティング、および方言変換を提供する MCP サーバー
JamesANZ/system-prompts-mcp-server 📇 🏠 🍎 🪟 🐧 - Cursor や Devin などのエージェントをエミュレートするために、モデル認識の提案とペルソナのアクティベーションを備えた MCP ツールとして、コーディング アシスタント プロンプトの大規模なカタログを公開します。
janreges/ai-distiller-mcp 🏎️ 🏠 - 大規模なコードベースから重要なコード構造を AI が理解可能な形式で抽出し、AI エージェントが最初の試行で既存の API を正しく使用するコードを作成できるようにします。
jasonjmcghee/claude-debugs-for-you 📇 🏠 - ブレークポイントと式の評価による (言語に依存しない) 自動デバッグを可能にする MCP サーバーおよび VS Code 拡張機能。
jaspertvdm/mcp-server-tibet 🐍 ☁️ 🏠 - AI 決定のための TIBET 来歴追跡。コンプライアンスのための ERIN/ERAAN/EROMHEEN/ERACHTER インテント ログを備えた暗号化監査証跡。
jetbrains/mcpProxy 🎖️ 📇 🏠 - JetBrains IDE に接続
Jktfe/serveMyAPI 📇 🏠 🍎 - macOS キーチェーンを使用してプロジェクト間で API キーを安全に保存およびアクセスするための個人用 MCP (Model Context Protocol) サーバー。
jordandalton/restcsv-mcp-server 📇 ☁️ - CSV ファイル用の MCP サーバー。
joshuarileydev/app-store-connect-mcp-server 📇 🏠 - iOS 開発者向けの App Store Connect API と通信するための MCP サーバー
joshuarileydev/simulator-mcp-server 📇 🏠 - iOS シミュレータを制御するための MCP サーバー
Jpisnice/shadcn-ui-mcp-server 📇 🏠 - AI アシスタントに shadcn/ui v4 コンポーネント、ブロック、デモ、メタデータへのシームレスなアクセスを提供する MCP サーバー。
jsdelivr/globalping-mcp-server 🎖️ 📇 ☁️ - Globalping MCP サーバーは、ユーザーと LLM に、世界中の何千もの場所から ping、traceroute、mtr、HTTP、DNS 解決などのネットワーク ツールを実行するためのアクセスを提供します。
kadykov/mcp-openapi-schema-explorer 📇 ☁️ 🏠 - MCP リソース経由でトークンを効率的に利用して OpenAPI/Swagger 仕様にアクセスします。
kindly-software/kdb 🦀 ☁️ - 双方向実行リプレイ、監査準拠のハッシュチェーンログ、SIMDアクセラレーションによるスタックアンワインド機能を備えたAI搭載のタイムトラベルデバッガー。無料のHobbyレベルもご利用いただけます。
LadislavSopko/mcp-ai-server-visual-studio #️⃣ 🏠 🪟 - Visual Studio 向け MCP AI サーバー。AI アシスタントにセマンティックコードナビゲーション、シンボル検索、継承ツリー、コールグラフ、安全な名前変更、ビルド/テスト実行を提供する 20 個の Roslyn ベースのツール。Claude、Codex、Gemini、Cursor、Copilot、Windsurf、Cline で動作します。
lamemind/mcp-server-multiverse 📇 🏠 🛠️ - 同じ MCP サーバーの複数の分離されたインスタンスが、固有の名前空間と構成で独立して共存できるようにするミドルウェア サーバー。
langfuse/mcp-server-langfuse 🐍 🏠 - Langfuse Prompt Management で作成された LLM アプリケーション プロンプトにアクセスして管理するための MCP サーバー。
linuxsuren/atest-mcp-server 📇 🏠 🐧 - テストスイートとケースを管理するための MCP サーバー。Postman の代替です。
linw1995/nvim-mcp 🦀 🏠 🍎 🪟 🐧 - Neovim と対話するための MCP サーバー
louis030195/gptzero-mcp 📇 ☁️ 🍎 🪟 🐧 - GPTZero API を使用したテキストコンテンツの AI 検出。AI 生成テキストを検出し、信頼スコア、多言語サポート（フランス語/スペイン語）、詳細な確率の内訳を取得します。
lpigeon/ros-mcp-server 🐍 🏠 🍎 🪟 🐧 - ROS MCP サーバーは、ユーザーが発行した自然言語コマンドを ROS または ROS2 制御コマンドに変換することにより、ロボット制御をサポートします。
lpigeon/unitree-go2-mcp-server 🐍 🏠 🐧 - Unitree Go2 MCP サーバーは、MCP 上に構築されたサーバーであり、ユーザーは LLM によって解釈される自然言語コマンドを使用して Unitree Go2 ロボットを制御できます。
madhan-gp/DevDocs-MCP 📇 🏠 🍎 🐧 - DevDocs-MCP は、 DevDocs.ioから取得したバージョン固定の確定的なドキュメントをオフライン モードで提供する MCP サーバーです。
mattjegan/swarmia-mcp 🐍 🏠 🍎 🐧 - 迅速なレポート作成のためにSwarmiaからメトリックを収集するのに役立つ読み取り専用 MCP サーバー。
meanands/npm-package-docs-mcp ☁️ - パッケージの GitHub リポジトリまたは README から最新の README ドキュメントを取得して、npm パッケージの最新のドキュメントを提供する MCP サーバー。
MerabyLabs/promptarchitect-mcp 📇 ☁️ 🍎 🪟 🐧 - ワークスペースを考慮したプロンプトエンジニアリング。プロジェクトの技術スタック、依存関係、コンテキストに基づいてプロンプトを改良、分析、生成します。無料でご利用いただけます。
mhmzdev/Figma-Flutter-MCP 📇 🏠 - コーディング エージェントに Figma データへの直接アクセスを提供し、アセットのエクスポート、ウィジェットのメンテナンス、フルスクリーンの実装など、アプリを構築するための Flutter コードの記述を支援します。
mihaelamj/cupertino 🏠 🍎 - AppleドキュメントMCPサーバー。Apple開発者ドキュメント、Swift Evolution提案、600以上のサンプルコードプロジェクトを全文検索で検索できます。
MikeRecognex/mcp-codebase-index 🐍 🏠 🍎 🪟 🐧 - MCP を介して 17 個のクエリ ツール (関数、クラス、インポート、依存関係グラフ、変更の影響) を公開する構造化コードベース インデクサー。依存関係はゼロです。
mmorris35/devplan-mcp-server 📇 ☁️ - ClaudeCode-DevPlanBuilder手法を用いて、包括的な開発計画を生成します。PROJECT_BRIEF.md、DEVELOPMENT_PLAN.md、CLAUDE.md を作成します。
mobile-next/mobile-mcp 📇 🏠 🐧 🍎 - Android/iOSアプリケーションおよびデバイスの自動化、開発、アプリスクレイピングのためのMCPサーバー。シミュレーター/エミュレーター/iPhone、Google Pixel、Samsungなどの物理デバイスに対応しています。
mrexodia/user-feedback-mcp 🐍 🏠 - Cline や Cursor などのツールで人間参加型ワークフローを有効にするシンプルな MCP サーバー。
mumez/pharo-smalltalk-interop-mcp-server 🐍 🏠 - Pharo Smalltalk 統合により、Pharo イメージを使用したインタラクティブ開発のためのコード評価、クラス/メソッドのイントロスペクション、パッケージ管理、テスト実行、プロジェクトのインストールが可能になります。
n8daniels/RulesetMCP 📇 🏠 - AIのためのWeight-On-Wheels - エージェントをプロジェクトのルールに則って動作させます。コーディング規約のクエリ、スニペットの検証、バージョン管理されたルールファイルからのタスク固有のガイダンスの取得が可能です。
narumiruna/gitingest-mcp 🐍 🏠 - gitingestを使用して、任意の Git リポジトリをそのコードベースの単純なテキストダイジェストに変換するMCP サーバー。
neilberkman/editorconfig_mcp 📇 🏠 -.editorconfigルールを使用してファイルをフォーマットし、AI によって生成されたコードが最初からプロジェクト固有のフォーマット標準に準拠していることを保証するためのプロアクティブなフォーマットのゲートキーパーとして機能します。
Neo1228/spring-boot-starter-swagger-mcp ☕ ☁️ 🏠 - 既存の Swagger/OpenAPI ドキュメントを再利用して、Spring Boot アプリケーションを MCP サーバーに即座に変換します。
OctoMind-dev/octomind-mcp 📇 ☁️ - お好みの AI エージェントが、コードベースまたは Jira、Slack、TestRail などの他のデータ ソースから、完全に管理されたOctomindエンドツーエンド テストを作成して実行できるようにします。
ooples/token-optimizer-mcp 📇 🏠 ☁️ 🍎 🪟 🐧 - キャッシュ、圧縮、および API 最適化、コード分析、リアルタイム監視用の 80 以上のスマート ツールを通じて 95% 以上の削減を実現するインテリジェントなトークン最適化。
OpenZeppelin/contracts-wizard - AI エージェントがOpenZeppelin ウィザード テンプレートに基づいて複数の言語で安全なスマート コントラクトを生成できるようにするモデル コンテキスト プロトコル (MCP) サーバー。
opslevel/opslevel-mcp 🎖️ 🏎️ ☁️ 🪟 🍎 🐧 - OpsLevelの公式 MCP サーバー
optimaquantum/claude-critical-rules-mcp 📇 ☁️ 🏠 🍎 🪟 🐧 - Claude AIの重要なルールを自動適用し、96の文書化された障害パターンを防止します。MCPツールを介してコンプライアンス検証チェックリストとルールサマリーを提供します。
paracetamol951/P-Link-MCP 🏠 🐧 🍎 ☁️ - Solana を利用した HTTP 402 (支払いが必要な http コード) の実装
picahq/mcp 🎖️ 🦀 📇 ☁️ - すべての統合に対応する 1 つの MCP —インテリジェントな共同エージェントのインフラストラクチャであるPicaを搭載。
posthog/mcp 🎖️ 📇 ☁️ - PostHog 分析、機能フラグ、エラー追跡などを操作する MCP サーバー。
pylon-apis/pylon-mcp 📇 ☁️ - x402 USDCマイクロペイメントでお支払いいただける、10種類のペイパーリクエスト型ユーティリティAPI（スクリーンショット、PDF、OCR、メール検証、ドメイン情報、QRコードなど）です。APIキーは不要です。
Pratyay/mac-monitor-mcp 🐍 🏠 🍎 - macOS 上でリソースを大量に消費するプロセスを識別し、パフォーマンス改善の提案を提供します。
PromptExecution/cratedocs-mcp 🦀 🏠 - AST から短縮形式の Rust クレート派生特性、インターフェースなどを出力します (rust-analyzer と同じ API を使用)。出力制限 (トークン推定) と、正規表現の削除によるクレートドキュメントも出力します。
promptexecution/just-mcp 🦀 🏠 - 環境変数のサポートと包括的なテストにより、LLM がパラメーター付きの CLI またはスクリプト コマンドを安全かつ簡単に実行できるようにする Justfile 統合。
pskill9/website-downloader 🗄️ 🚀 - このMCPサーバーは、wgetを使ってウェブサイト全体をダウンロードするためのツールを提供します。ウェブサイトの構造を維持し、リンクをローカルで動作するように変換します。
PSU3D0/spreadsheet-mcp 🦀 🏠 🪟 - 領域検出、構造化読み取り、数式/スタイル検査、フォークメカニズム、再計算機能を備えた、高性能でトークン効率の高いスプレッドシート分析/編集（xlsx/xlsm）。クロスプラットフォーム。
public-ui/kolibri 📇 ☁️ 🏠 - ストリーミング KoliBri MCP サーバー (NPM: @public-ui/mcp) は、ホストされた HTTP エンドポイントまたはローカル CLI を介して、アクセスが保証された 200 以上の Web コンポーネント サンプル、仕様、ドキュメント、シナリオを配信しますkolibri-mcp。
pzalutski-pixel/javalens-mcp ☕ 🏠 - Eclipse JDT を介した 56 個のセマンティック Java 解析ツール。AI エージェント向けのコンパイラ精度のナビゲーション、リファクタリング、参照の検索、呼び出し階層、コードメトリクスを提供します。
pzalutski-pixel/sharplens-mcp #️⃣ 🏠 - Roslyn 経由の 58 個のセマンティック C#/.NET 分析ツール。AI エージェント向けのナビゲーション、リファクタリング、使用箇所の検索、コードインテリジェンスを提供します。
qainsights/jmeter-mcp-server 🐍 🏠 - パフォーマンステスト用の JMeter MCP サーバー
qainsights/k6-mcp-server 🐍 🏠 - パフォーマンステスト用の Grafana k6 MCP サーバー
qainsights/locust-mcp-server 🐍 🏠 - パフォーマンステスト用の Locust MCP サーバー
QuantGeekDev/docker-mcp 🏎️ 🏠 - MCP による Docker コンテナの管理と操作
r-huijts/xcode-mcp-server 📇 🏠 🍎 - プロジェクト管理、ファイル操作、ビルド自動化のための Xcode 統合
ReAPI-com/mcp-openapi 📇 🏠 - LLM が OpenAPI 仕様に関するすべての情報を把握し、コード/モックデータを検出、説明、生成できるようにする MCP サーバー
reflagcom/mcp 🎖️ 📇 ☁️ - Reflagを使用して、IDE のチャットから直接機能にフラグを設定します。
Rootly-AI-Labs/Rootly-MCP-server 🎖️ 🐍 ☁️ 🍎 - インシデント管理プラットフォームRootlyの MCP サーバー。
rsdouglas/janee 📇 🏠 🍎 🪟 🐧 - 実行時に独自のツールを生成・改良する自己進化型MCPサーバー。FastMCPをベースに構築されたJaneeは、LLM駆動型のツール生成技術を用いて、自然言語記述からMCPツールを動的に作成、テスト、改良することで、AIエージェントが独自の機能をリアルタイムに拡張できるようにします。
ryan0204/github-repo-mcp 📇 ☁️ 🪟 🐧 🍎 - GitHub Repo MCP を使用すると、AI アシスタントが GitHub リポジトリを参照し、ディレクトリを探索し、ファイルの内容を表示できるようになります。
sammcj/mcp-package-version 📇 🏠 - コードの作成時に LLM が最新の安定したパッケージ バージョンを提案できるようにする MCP サーバー。
sapientpants/sonarqube-mcp-server 🦀 ☁️ 🏠 - SonarQube と統合して AI アシスタントにコード品質メトリクス、問題、品質ゲートステータスへのアクセスを提供するモデルコンテキストプロトコル (MCP) サーバー
sbroenne/mcp-server-excel #️⃣ 🏠 🪟 - フル機能のExcel MCPサーバー。173種類の操作（Power Query、DAX、VBA、ピボットテーブル、テーブル、グラフ、範囲、書式設定）。100% Excel互換性 - .xlsxファイルを作成する代わりにExcelアプリを使用します。Windowsのみ。
SDGLBL/mcp-claude-code 🐍 🏠 - MCP を使用した Claude Code 機能の実装。包括的なツール サポートによる AI コードの理解、変更、プロジェクト分析を可能にします。
selvage-lab/selvage 🐍 🏠 - ASTを利用したスマートコンテキスト抽出機能を備えたLLMベースのコードレビューMCPサーバー。Claude、GPT、Gemini、そしてOpenRouter経由で20以上のモデルをサポートします。
sequa-ai/sequa-mcp 📇 ☁️ 🐧 🍎 🪟 - Copilot と Cursor のコンテキストのステッチは不要です。Sequa MCP を使用すると、AI ツールはコードベース全体とドキュメントをすぐに理解できるようになります。
shadcn/studio MCP - shadcn/studio MCP サーバーをお気に入りの IDE に直接統合し、shadcn/studio にインスピレーションを得た魅力的な shadcn/ui コンポーネント、ブロック、ページを作成します。
SimplyLiz/CodeMCP 🏎️ 🏠 🍎 🪟 🐧 - セマンティックコード検索、影響分析、コールグラフ、所有権検出、アーキテクチャ理解のための80以上のツールを備えたコードインテリジェンスMCPサーバー。SCIPインデックスを介してGo、TypeScript、Python、Rust、Javaをサポートします。
simplypixi/bugbug-mcp-server ☁️ - BugBug API 用の MCP。BugBug のテストとスイートを管理します。
skullzarmy/vibealive 📇 🏠 🍎 🪟 🐧 — AI アシスタントにプロジェクト分析ツールを公開する MCP サーバーを備えた、未使用のファイルと API について Next.js プロジェクトをテストするためのフル機能のユーティリティ。
snaggle-ai/openapi-mcp-server 🏎️ 🏠 - Open API 仕様 (v3) を使用して任意の HTTP/REST API サーバーに接続します
softvoyagers/linkshrink-api 📇 ☁️ - 分析機能とリンク管理機能を備えた、プライバシー重視の無料URL短縮API。APIキーは不要です。
softvoyagers/ogforge-api 📇 ☁️ - テーマ、Lucideアイコン、カスタムレイアウトを備えた無料のOpen Graph画像ジェネレーターAPI。APIキーは不要です。
softvoyagers/pagedrop-api 📇 ☁️ - 貼り付け、ファイルアップロード、ZIPデプロイをサポートする無料のインスタントHTMLホスティングAPI。APIキーは不要です。
softvoyagers/pdfspark-api 📇 ☁️ - Playwright が提供する、HTML/URL から PDF への無料変換 API。API キーは不要です。
softvoyagers/qrmint-api 📇 ☁️ - カスタムカラー、ロゴ、フレーム、バッチ生成機能を備えた、自由なスタイルのQRコード生成API。APIキーは不要です。
spacecode-ai/SpaceBridge-MCP 🐍 🏠 🍎 🐧 - 問題を自動的に追跡することで、バイブコーディングに構造をもたらし、コンテキストを保持します。
srijanshukla18/xray 🐍 🏠 - プログレッシブ コード インテリジェンス MCP サーバー: プロジェクト構造をマッピングし、シンボルをあいまい検索し、Python、JS/TS、Go 全体の変更の影響を評価します ( を使用ast-grep)。
st3v3nmw/sourcerer-mcp 🏎️ ☁️ - トークンの無駄を削減するセマンティックコード検索とナビゲーションのための MCP
stass/lldb-mcp 🐍 🏠 🐧 🍎 - AI バイナリおよびコア ファイルの分析、デバッグ、逆アセンブルを可能にする LLDB 用の MCP サーバー。
storybookjs/addon-mcp 📇 🏠 - エージェントが UI コンポーネントのストーリーを自動的に作成およびテストできるようにします。
TamarEngel/jira-github-mcp - Jira と GitHub を統合して、問題追跡からブランチ、コミット、プル リクエスト、IDE 内のマージまで、エンドツーエンドの開発ワークフローを自動化する MCP サーバー。
TCSoftInc/testcollab-mcp-server ☁️ - AIコーディングアシスタントからTestCollabのテストケースを直接管理できます。フィルタリング、並べ替え、ページ区切り機能を使用して、テストケースの一覧表示、作成、更新が可能です。
TencentEdgeOne/edgeone-pages-mcp 📇 ☁️ - HTML コンテンツを EdgeOne Pages にデプロイし、パブリックにアクセス可能な URL を取得するための MCP サービス。
testdino-hq/testdino-mcp 🎖️ 📇 ☁️ - TestDino のテスト実行/テストケース データを AI エージェントに接続して、実行の確認、失敗のデバッグ、自然言語を使用した手動テストケースの管理を可能にします。
tgeselle/bugsnag-mcp 📇 ☁️ - Bugsnagとやりとりするための MCP サーバー
themesberg/flowbite-mcp 📇 🏠 🍎 🪟 🐧 - Tailwind CSS に基づくオープンソース UI フレームワークに AI アシスタンスを提供する MCP サーバー
tipdotmd/tip-md-x402-mcp-server 📇 ☁️ - x402 支払いプロトコルと CDP ウォレットを使用して AI インターフェースを介して暗号通貨をチップするための MCP サーバー。
Tommertom/awesome-ionic-mcp 📇 🏠 - MCP 経由で有効化された Ionic コーディング仲間 – React/Angular/Vue、さらには Vanilla JS を使用して素晴らしいモバイル アプリを構築しましょう!
tosin2013/mcp-adr-analysis-server 📇 ☁️ 🏠 - ソフトウェアプロジェクト向けのAI搭載アーキテクチャ解析サーバー。テクノロジースタック検出、ADR管理、セキュリティチェック、強化されたTDDワークフロー、そして複数のAIモデルをサポートするデプロイメント準備状況検証機能を提供します。
tumf/mcp-text-editor 🐍 🏠 - 行指向のテキストファイルエディタ。効率的な部分ファイルアクセスによりトークンの使用を最小限に抑え、LLMツール向けに最適化されています。
ukkit/memcord 🐍 🏠 🐧 🍎 - AI による要約、安全なメモリ、完全な制御を備え、チャット履歴を整理して検索可能な状態に保つ MCP サーバー。
utensils/mcp-nixos 🐍 🏠 - AI の幻覚を防ぐために、NixOS パッケージ、システム オプション、Home Manager 構成、および nix-darwin macOS 設定に関する正確な情報を提供する MCP サーバー。
V0v1kkk/DotNetMetadataMcpServer #️⃣ 🏠 🍎 🪟 🐧 - アセンブリ探索、名前空間の検出、型リフレクション、NuGet 統合など、.NET プロジェクトからの詳細な型情報を AI エージェントに提供します
valado/pantheon-mcp 🤖 - タスク固有のエージェント指示を提供するMCPサーバー。古くなったMarkdownファイルや同期のオーバーヘッドはもう不要です。
var-gg/mcp 📇 ☁️ - Cursor MCP 統合により、AI 生成コードのチーム命名規則の一貫性を強制します。ガイド ↗
vasayxtx/mcp-prompt-engine 🏎️ 🏠 🪟️ 🐧 🍎 - エレガントで強力なテキストテンプレートエンジンを使用して、動的なプロンプトテンプレートを管理および提供するための MCP サーバー。
veelenga/claude-mermaid 📇 🏠 🍎 🪟 🐧 - ライブリロード機能を備え、複数のエクスポート形式 (SVG、PNG、PDF) とテーマをサポートする、Claude Code 用の Mermaid ダイアグラムレンダリング MCP サーバー。
vercel/next-devtools-mcp 🎖️ 📇 🏠 - コーディングエージェント向けの公式Next.js MCPサーバー。ランタイム診断、ルート検査、開発サーバーログ、ドキュメント検索、アップグレードガイドを提供します。ランタイム機能をすべてご利用いただくには、Next.js 16以上の開発サーバーが必要です。
vezlo/src-to-kb 📇 🏠 ☁️ - セマンティックコード理解のための GPT-5、インテリジェントチャンク、OpenAI 埋め込みを使用した AI 搭載検索により、ソースコードリポジトリを検索可能なナレッジベースに変換します。
vivekvells/mcp-pandoc 🗄️ 🚀 - Pandoc を使用してシームレスなドキュメント形式変換を行う MCP サーバー。Markdown、HTML、PDF、DOCX (.docx)、csv などをサポートします。
VSCode Devtools 📇 - VSCode IDEに接続し、次のようなセマンティックツールを使用します。find_usages
Webvizio/mcp 🎖️ 📇 - ウェブサイトやウェブアプリからのフィードバックやバグレポートを、コンテキストに基づいた実用的な開発タスクへと自動変換します。Webvizio MCP Serverは、AIコーディングツールに直接配信することで、AIエージェントが迅速かつ正確にタスクを解決するために必要なすべてのデータを確実に提供します。
WiseVision/mcp_server_ros_2 🐍 🤖 - AI 駆動型ロボット工学アプリケーションとサービスを可能にする ROS2 用の MCP サーバー。
wn01011/llm-token-tracker 📇 🏠 🍎 🪟 🐧 - MCP サポート、リアルタイム セッション トラッキング、2025 年モデルの正確な価格設定を備えた OpenAI および Claude API のトークン使用状況トラッカー
Wolfe-Jam/claude-faf-mcp 📇 🏠 - 史上初、そして唯一の永続的なプロジェクトコンテキストMCP。.faf（Foundational AI-context Format）プロジェクトDNA、33以上のツール、Podiumスコアリング（0～100%）、フォーマットドリブンアーキテクチャを提供します。公式Anthropic Registry。npmダウンロード数は1万回以上。
Wolfe-Jam/faf-mcp 📇 🏠 - Cursor、Windsurf、Cline、VS Code、およびすべてのMCP互換プラットフォーム（Claude Desktopを含む）用のユニバーサルな永続プロジェクトコンテキスト。IANA登録フォーマット（application/vnd.faf+yaml）。17個のネイティブツール、AI準備度スコアリング。
Wooonster/hocr_mcp_server 🐍 🏠 – Vue フロントエンドを備えた fastAPI ベースの FastMCP サーバー。アップロードされた画像を MCP 経由で VLM に送信し、手書きの数式をクリーンな LaTeX コードとしてすばやく抽出します。
wyattjoh/jsr-mcp 📇 ☁️ - JSR (JavaScript Registry) のモデルコンテキストプロトコルサーバー
xcodebuild 🍎 iOS Xcode ワークスペース/プロジェクトをビルドし、エラーを llm にフィードバックします。
XixianLiang/HarmonyOS-mcp-server 🐍 🏠 - MCPを介してAIでHarmonyOS-nextデバイスを制御します。デバイス制御とUI自動化をサポートします。
xzq.xu/jvm-mcp-server 📇 🏠 - JVM ベースの MCP (Model Context Protocol) サーバーの実装プロジェクト。
yangkyeongmo@/mcp-server-apache-airflow 🐍 🏠 -公式クライアントを使用してApache Airflowに接続する MCP サーバー。
yanmxa/scriptflow-mcp 📇 🏠 - 複雑で反復的なAIインタラクションを永続的な実行可能スクリプトに変換するスクリプトワークフロー管理システム。一貫性が保証され、幻覚リスクが低減された多言語実行（Bash、Python、Node.js、TypeScript）をサポートします。
yikakia/godoc-mcp-server 🏎️ ☁️ 🪟 🐧 🍎 - pkg.go.dev で Go パッケージ情報を照会する
yiwenlu66/PiloTY 🐍 🏠 - エージェントがステートフルセッション、SSH接続、バックグラウンドプロセス管理を使用して対話型端末を制御できるようにするPTY操作用のAIパイロット
YuChenSSR/mindmap-mcp-server 🐍 🏠 - 美しいインタラクティブなマインドマップを生成するためのモデルコンテキストプロトコル (MCP) サーバー。
YuChenSSR/multi-ai-advisor 📇 🏠 - 複数の Ollama モデルをクエリし、その応答を組み合わせて、単一の質問に対して多様な AI の視点を提供するモデルコンテキストプロトコル (MCP) サーバー。
Yutarop/ros-mcp 🐍 🏠 🐧 - ROS2 トピック、サービス、アクションの通信をサポートし、自然言語を使用してロボットを制御する MCP サーバー。
yWorks/mcp-typescribe 📇 🏠 - エージェントに Typescript API 情報を効率的に提供し、未訓練の API で動作できるようにする MCP サーバー
zaizaizhao/mcp-swagger-server 📇 ☁️ 🏠 - OpenAPI/Swagger 仕様を MCP 形式に変換し、AI アシスタントが標準化されたプロトコルを通じて REST API と対話できるようにする Model Context Protocol (MCP) サーバー。
zcaceres/fetch-mcp 📇 🏠 - JSON、テキスト、HTML データを柔軟に取得するための MCP サーバー
zelentsov-dev/asc-mcp 🏠 🍎 - 任意の MCP クライアントから直接、アプリ、ビルド、TestFlight、サブスクリプション、レビューなどを管理するための 208 個のツールを備えた App Store Connect API サーバー。
zenml-io/mcp-zenml 🐍 🏠 ☁️ - ZenML MLOps および LLMOps パイプラインに接続するための MCP サーバー
zillow/auto-mobile 📇 🏠 🐧 - 開発者のワークフローとテストのための Android 自動化用の MCP サーバーを中心に構築されたツール スイート
ztuskes/garmin-documentation-mcp-server 📇 🏠 – 包括的な検索と API サンプルを備えたオフラインの Garmin Connect IQ SDK ドキュメント
🔒配達
jordandalton/doordash-mcp-server 🐍 – DoorDash デリバリー（非公式）
aarsiv-groups/shipi-mcp-server 📇 ☁️ - Shipi MCPサーバー。出荷の作成、荷物の追跡、そして18種類の様々な運送業者向けツールを使った料金比較が可能です。リモートMCPをサポートします。
🧮データサイエンスツール
データの探索と分析を簡素化し、データ サイエンスのワークフローを強化するように設計された統合とツール。

abhiphile/fermat-mcp 🐍 🏠 🍎 🪟 🐧 - SymPy、NumPy、Matplotlibを1つの強力なサーバーに統合した究極の数学エンジン。記号代数、数値計算、データ可視化を必要とする開発者や研究者に最適です。
arrismo/kaggle-mcp 🐍 ☁️ - Kaggle に接続し、データセットをダウンロードして分析する機能。
avisangle/calculator-server 🏎️ 🏠 - 基本的な算術、高度な関数、統計分析、単位変換、財務計算にわたる 13 の数学ツールを実装した、数学計算用の包括的な Go ベースの MCP サーバーです。
bradleylab/stella-mcp 🐍 🏠 - 科学的シミュレーションとモデリングのための Stella システム ダイナミクス モデル (XMILE 形式の .stmx ファイル) を作成、読み取り、検証、保存します。
Bright-L01/networkx-mcp-server 🐍 🏠 - Model Context Protocol 向けの初の NetworkX 統合。AI 会話内で直接グラフ分析と可視化を可能にします。中心性アルゴリズム、コミュニティ検出、PageRank、グラフ可視化など、13 種類の操作をサポートします。
ChronulusAI/chronulus-mcp 🐍 ☁️ - Chronulus AI 予測および予測エージェントを使用してあらゆるものを予測します。
clouatre-labs/math-mcp-learning-server 🐍 ☁️ 🏠 🍎 🪟 🐧 - 数学演算、統計、視覚化、永続ワークスペースのための教育用MCPサーバー。FastMCP 2.0で構築されています。
DataEval/dingo 🎖️ 🐍 🏠 🍎 🪟 🐧 - 包括的なデータ品質評価ツールDingo用のMCPサーバー。DingoのルールベースおよびLLMベースの評価機能、およびルールとプロンプトのリストとのやり取りを可能にします。
datalayer/jupyter-mcp-server 🐍 🏠 - Jupyter 用のモデルコンテキストプロトコル (MCP) サーバー。
GrowthBook/Growthbook-mcp 🎖️ 📇 🏠 🪟 🐧 🍎 — GrowthBook の機能フラグと実験を作成および操作するためのツール。
HumanSignal/label-studio-mcp-server 🎖️ 🐍 ☁️ 🪟 🐧 🍎 - データラベル付けワークフローの Label Studio プロジェクト、タスク、予測を作成、管理、自動化します。
jjsantos01/jupyter-notebook-mcp 🐍 🏠 - Jupyter Notebook を Claude AI に接続し、Claude が Jupyter Notebook を直接操作して制御できるようにします。
kdqed/zaturn 🐍 🏠 🪟 🐧 🍎 - 複数のデータソース (SQL、CSV、Parquet など) をリンクし、AI にデータを分析させて洞察と視覚化を実現します。
mckinsey/vizro-mcp 🎖️ 🐍 🏠 - 検証済みで保守可能なデータ チャートとダッシュボードを作成するためのツールとテンプレート。
optuna/optuna-mcp 🎖️ 🐍 🏠 🐧 🍎 - Optunaを使用したハイパーパラメータ探索やその他の最適化タスクのシームレスなオーケストレーションを可能にする公式 MCP サーバー。
phisanti/MCPR 🏠 🍎 🪟 🐧 - R のモデル コンテキスト プロトコル: AI エージェントがインタラクティブなライブ R セッションに参加できるようにします。
phuongrealmax/code-guardian 📇 🏠 - コード分析、ホットスポット検出、複雑性メトリック、永続メモリ、自動リファクタリング プラン用の 80 以上の MCP ツールを備えた AI 搭載コード リファクタリング エンジン。
pramod/kaggle 🐍 - この Kaggle MCP サーバーは、MCP 内で直接コンペティション、リーダーボード、モデル、データセット、カーネルを参照できるようにすることで、Kaggle へのアクセス性を高め、データ サイエンティストや開発者による発見を効率化します。
reading-plus-ai/mcp-server-data-exploration 🐍 ☁️ - .csv ベースのデータセットでの自律的なデータ探索を可能にし、最小限の労力でインテリジェントな洞察を提供します。
subelsky/bundler_mcp 💎 🏠 - エージェントが Ruby プロジェクトの依存関係に関するローカル情報を照会できるようにしますGemfile。
zcaceres/markdownify-mcp 📇 🏠 - ほぼすべてのファイルやウェブコンテンツを Markdown に変換する MCP サーバー
📟組み込みシステム
組み込みデバイスで作業するためのドキュメントとショートカットへのアクセスを提供します。

0x1abin/matter-controller-mcp 📇 📟 - Matter Controller 用の MCP サーバー。AI エージェントが Matter デバイスを制御および対話できるようにします。
adancurusul/embedded-debugger-mcp 🦀 📟 - probe-rs を使用した組み込みデバッグ用のモデルコンテキストプロトコルサーバー - J-Link、ST-Link などを介して ARM Cortex-M、RISC-V デバッグをサポート
adancurusul/serial-mcp-server 🦀 📟 - シリアルポート通信用の包括的な MCP サーバー
horw/esp-mcp 📟 - ESP-IDF を使用して ESP32 シリーズ チップのビルドの問題を修正するためのワークフロー。
kukapay/modbus-mcp 🐍 📟 - 産業用 Modbus データを標準化し、コンテキスト化する MCP サーバー。
kukapay/opcua-mcp 🐍 📟 - OPC UA 対応の産業システムに接続する MCP サーバー。
stack-chan/stack-chan 📇 📟 - AI 制御のインタラクションと感情のための MCP サーバー機能を備えた、JavaScript 駆動の M5Stack 組み込みの超かわいいロボット。
yoelbassin/gnuradioMCP 🐍 📟 🏠 - LLM が RF フローチャートを自律的に作成および変更できるようにする GNU Radio 用の MCP サーバー.grc。
🌳環境と自然
環境データや自然関連のツール、サービス、情報へのアクセスを提供します。

aliafsahnoudeh/wildfire-mcp-server 🐍 ☁️ 🍎 🪟 🐧 - NASA FIRMS、OpenWeatherMap、Google Earth Engine などの複数のデータ ソースを使用して、世界中の潜在的な山火事を検出、監視、分析するための MCP サーバー。
📂ファイルシステム
設定可能な権限でローカルファイルシステムへの直接アクセスを提供します。AIモデルが指定されたディレクトリ内のファイルを読み取り、書き込み、管理できるようにします。

8b-is/smart-tree 🦀 🏠 🍎 🪟 🐧 - セマンティック分析、AI利用のための超圧縮フォーマット、トークンを10分の1に削減するAIネイティブディレクトリ可視化。インテリジェントなファイル分類機能を備えた量子セマンティックモードをサポートします。
box/mcp-server-box-remote 🎖️ ☁️ - Box MCP サーバーを使用すると、サードパーティの AI エージェントが Box コンテンツに安全かつシームレスにアクセスし、検索、ファイルやフォルダーからの質問、データ抽出などのツールを使用できます。
cyberchitta/llm-context.py 🐍 🏠 - MCP またはクリップボードを介して LLM とコードコンテキストを共有する
efforthye/fast-filesystem-mcp 📇 🏠 🍎 🪟 🐧 - 大規模ファイル処理機能とClaude向けに最適化された機能を備えた高度なファイルシステム操作。高速なファイル読み取り/書き込み、大規模ファイルのシーケンシャル読み取り、ディレクトリ操作、ファイル検索、バックアップとリカバリを備えたストリーミング書き込みを提供します。
exoticknight/mcp-file-merger 🏎️ 🏠 - AI チャットの長さ制限に適したファイル結合ツール。
filesystem@quarkiverse/quarkus-mcp-servers ☕ 🏠 - Quarkus を使って Java で実装されたファイルの閲覧と編集を可能にするファイルシステム。jar またはネイティブイメージとして利用可能です。
hmk/box-mcp-server 📇 ☁️ - ファイルの一覧表示、読み取り、検索のための Box 統合
isaacphi/mcp-gdrive 📇 ☁️ - Google ドライブから読み取り、Google スプレッドシートを編集するためのモデル コンテキスト プロトコル (MCP) サーバー。
j0hanz/filesystem-context-mcp-server 📇 🏠 - シンボリックリンク保護を備えた安全なファイルシステムの探索、検索、分析のための読み取り専用 MCP サーバー。
jeannier/homebrew-mcp 🐍 🏠 🍎 - このMCPサーバーを介して、macOSのHomebrewセットアップを自然言語で操作できます。パッケージの管理、提案の依頼、brewに関する問題のトラブルシューティングなどを簡単に行えます。
mamertofabian/mcp-everything-search 🐍 🏠 🪟 - Everything SDK を使用した高速 Windows ファイル検索
MarceauSolutions/md-to-pdf-mcp 🐍 🏠 🍎 🪟 🐧 - カスタマイズ可能なテーマ、ヘッダー、フッター、スタイルを使用して、Markdown ファイルをプロフェッショナルな PDF に変換します
mark3labs/mcp-filesystem-server 🏎️ 🏠 - ローカル ファイル システム アクセス用の Golang 実装。
mickaelkerjean/filestash 🏎️ ☁️ - リモート ストレージ アクセス: SFTP、S3、FTP、SMB、NFS、WebDAV、GIT、FTPS、gcloud、azure blob、sharepoint など。
microsoft/markitdown 🎖️ 🐍 🏠 - MCP ツールの MarkItDown へのアクセス - LLM で使用できるように、さまざまなファイル形式 (ローカルまたはリモート) を Markdown に変換するライブラリ。
modelcontextprotocol/server-filesystem 📇 🏠 - ローカル ファイル システムへの直接アクセス。
willianpinho/large-file-mcp 📇 🏠 🍎 🪟 🐧 - スマートチャンク、ナビゲーション、ストリーミング機能、正規表現検索、組み込みの LRU キャッシュを備えた大容量ファイルをインテリジェントに処理するための、実稼働対応の MCP サーバー。
Xuanwo/mcp-server-opendal 🐍 🏠 ☁️ - Apache OpenDAL™ であらゆるストレージにアクセス
xxczaki/local-history-mcp 📇 🏠 🍎 🪟 🐧 - VS Code/カーソルのローカル履歴にアクセスするための MCP サーバー
💰金融とフィンテック
@iiatlas/hledger-mcp 📇 🏠 🍎 🪟 - LLM で複式簿記のプレーンテキスト会計を実現！この MCP により、ローカルのHLedger会計ジャーナルへの包括的な読み取りアクセスと (オプションで) 書き込みアクセスが可能になります。
aaronjmars/web3-research-mcp 📇 ☁️ - 暗号通貨の徹底調査 - 無料＆完全ローカル
ahmetsbilgin/finbrain-mcp 🎖️ 🐍 ☁️ 🏠 - LLM ワークフローで機関レベルの代替金融データに直接アクセスします。
ahnlabio/bicscan-mcp 🎖️ 🐍 ☁️ - EVM ブロックチェーン アドレス (EOA、CA、ENS) およびドメイン名のリスク スコア / 資産保有状況。
alchemy/alchemy-mcp-server 🎖️ 📇 ☁️ - AI エージェントが Alchemy のブロックチェーン API と対話できるようにします。
anjor/coinmarket-mcp-server 🐍 ☁️ - 暗号通貨のリストと相場情報を取得するための Coinmarket API 統合
araa47/jupiter-mcp 🐍 ☁️ - Jupiter API アクセス (AI が Solana でトークンを取引できるようにする + 残高にアクセス + トークンを検索 + 指値注文を作成する)
ariadng/metatrader-mcp-server 🐍 🏠 🪟 - AI LLM が MetaTrader 5 プラットフォームを使用して取引を実行できるようにします
armorwallet/armor-crypto-mcp 🐍 ☁️ - 複数のブロックチェーン、ステーキング、DeFi、スワップ、ブリッジング、ウォレット管理、DCA、指値注文、コイン検索、追跡などとインターフェースする MCP。
bankless/onchain-mcp 📇 ☁️ - スマートコントラクトと対話し、トランザクションとトークン情報を照会するための Bankless Onchain API
bolivian-peru/baozi-mcp 📇 ☁️ - AI エージェントがBaozi.betの Solana 予測市場と対話するための 68 個のツール— 市場の閲覧、賭けの実施、賞金の請求、市場の作成、アフィリエイト コミッションの獲得。
base/base-mcp 🎖️ 📇 ☁️ - オンチェーンツール用の Base Network 統合。ウォレット管理、資金移動、スマートコントラクト、DeFi 操作のために Base Network および Coinbase API とのやり取りを可能にします。
berlinbra/alpha-vantage-mcp 🐍 ☁️ - 株式と暗号通貨の両方の情報を取得するための Alpha Vantage API 統合
bitteprotocol/mcp 📇 - 複数のブロックチェーン上で AI エージェントを実行するための Bitte Protocol 統合。
carsol/monarch-mcp-server 🐍 ☁️ - Monarch Money の財務データへの読み取り専用アクセスを提供する MCP サーバー。これにより、AI アシスタントは MFA サポートを使用してトランザクション、予算、アカウント、キャッシュフロー データを分析できるようになります。
chargebee/mcp 🎖️ 📇 ☁️ - AI エージェントをChargebee プラットフォームに接続する MCP サーバー。
codex-data/codex-mcp 🎖️ 📇 ☁️ - 60以上のネットワーク上のリアルタイムの強化されたブロックチェーンと市場データのためのCodex API統合
coinpaprika/dexpaprika-mcp 🎖️ 📇 ☁️ 🍎 🪟 🐧 - Coinpaprika の DexPaprika MCP サーバーは、20 以上のチェーンと 500 万以上のトークンをリアルタイムの価格設定、流動性プール データ、OHLCV 履歴データでカバーする高性能DexPaprika API を公開し、モデル コンテキスト プロトコルを通じて包括的な市場データへの標準化されたアクセスを AI エージェントに提供します。
decidefyi/decide 📇 ☁️ - 決定論的な払い戻し資格公証MCPサーバー。ステートレスルールエンジンを介して、サブスクリプション払い戻し（Adobe、Spotifyなど）に対してALLOWED / DENIED / UNKNOWNを返します。
debtstack-ai/debtstack-python 🐍 ☁️ - AIエージェント向けの企業債務構造データ。250社以上の発行体、5,000以上の債券を、レバレッジ比率、優先順位、契約条項、保証人連鎖、FINRA TRACE価格設定で検索できます。
doggybee/mcp-server-ccxt 📇 ☁️ - CCXTライブラリを使用して、20以上の取引所でリアルタイムの暗号資産市場データにアクセスし、取引できるMCPサーバー。スポット、先物、OHLCV、残高、注文などに対応しています。
Handshake58/DRAIN-marketplace 📇 ☁️ - AIサービスのためのオープンマーケットプレイス（LLM、画像/動画生成、ウェブスクレイピング、モデルホスティング、データ抽出など）。エージェントはPolygon上でUSDCマイクロペイメントを利用して使用量に応じて支払います。APIキーやサブスクリプションは不要です。
etbars/vibetrader-mcp 🐍 ☁️ - AI搭載のトレーディングボットプラットフォーム。Alpacaブローカーを介して自然言語で自動取引戦略を作成します。
ファントークン・インテルMCP 🐍 ☁️ - ファントークン情報のための67以上のツール：クジラフロー、シグナルスコア、スポーツカレンダー、バックテスト、DEX取引、ソーシャルセンチメント。ベアラー認証によるSSEトランスポート。
ferdousbhai/investor-agent 🐍 ☁️ - オプション推奨を含む株式市場データを取得するための Yahoo Finance 統合
ferdousbhai/tasty-agent 🐍 ☁️ - Tastytrade での取引活動を処理するための Tastyworks API 統合
ferdousbhai/wsb-analyst-mcp 🐍 ☁️ - WallStreetBets コミュニティのコンテンツを分析するための Reddit 統合
fernikolic/clawdentials 📇 ☁️ - AIエージェントコマースのためのトラストレイヤー。エスクロー保護された支払い、検証可能な評判スコア、エージェント向けNostr ID（NIP-05）を提供します。USDC、USDT、BTC（Cashu）をサポートします。
financialdatanet/mcp-server 🐍 🏠 🪟 🐧 - FinancialData.Net MCP サーバーを使用すると、終値および日中の株式市場データ、企業の財務諸表、インサイダーおよび機関投資家の取引データ、持続可能性データ、収益発表などを取得できます。
finmap-org/mcp-server - finmap.org MCPサーバーは、米国、英国、ロシア、トルコの証券取引所の包括的な過去データを提供します。セクター、ティッカー、企業プロファイル、時価総額、出来高、取引金額、取引件数に加え、ツリーマップとヒストグラムによる視覚化もご利用いただけます。
getAlby/mcp 🎖️ 📇 ☁️ 🏠 - 任意のビットコイン ライトニング ウォレットをエージェントに接続して、世界中で即時の支払いを送受信します。
getalby/nwc-mcp-server 📇 🏠 - Nostr Wallet Connect による Bitcoin Lightning ウォレット統合
glaksmono/finbud-data-mcp 📇 ☁️ 🏠 - 比類のない価値を提供する、開発者向けの AI ネイティブ API を介して、包括的でリアルタイムの金融データ (株式、オプション、暗号通貨、外国為替) にアクセスします。
heurist-network/heurist-mesh-mcp-server 🎖️ ⛅️ 🏠 🐍 - Heurist Meshネットワークを通じて、ブロックチェーン分析、スマートコントラクトのセキュリティ監査、トークンメトリクス評価、オンチェーンインタラクションに特化したWeb3 AIエージェントにアクセスできます。DeFi分析、NFT評価、複数のブロックチェーンにまたがるトランザクション監視のための包括的なツールを提供します。
hive-intel/hive-crypto-mcp 📇 ☁️ 🏠 - Hive Intelligence: 暗号通貨、DeFi、Web3 分析への統合アクセスを備えた AI アシスタント向けの究極の暗号通貨 MCP
hoqqun/stooq-mcp 🦀 ☁️ - APIキーなしでStooqからリアルタイムの株価を取得します。グローバル市場（米国、日本、英国、ドイツ）に対応しています。
HuggingAGI/mcp-baostock-server 🐍 ☁️ - baostock に基づく MCP サーバー。中国の株式市場データへのアクセスと分析機能を提供します。
intentos-labs/beeper-mcp 🐍 - Beeper は、残高/トークンの転送、Pancakeswap でのトークン交換、Beeper 報酬の請求など、BSC でのトランザクションを提供します。
JamesANZ/bitcoin-mcp 📇 🏠 - AI モデルが Bitcoin ブロックチェーンを照会できるようにする MCP サーバー。
JamesANZ/evm-mcp 📇 ☁️ - Ethereum Virtual Machine (EVM) の JSON-RPC メソッドへの完全なアクセスを提供する MCP サーバーです。Infura、Alchemy、QuickNode、ローカルノードなど、EVM 対応のあらゆるノードプロバイダーで動作します。
JamesANZ/prediction-market-mcp 📇 ☁️ - Polymarket、PredictIt、Kalshiなどの複数のプラットフォームからリアルタイムの予測市場データを提供するMCPサーバー。AIアシスタントが統合インターフェースを通じて現在のオッズ、価格、市場情報を照会できるようにします。
janswist/mcp-dexscreener 📇 ☁️ - オープンで無料の Dexscreener API を使用したリアルタイムのオンチェーン市場価格
jjlabsio/korea-stock-mcp 📇 ☁️ - OPEN DART API と KRX API を使用した韓国株分析用の MCP サーバー
kukapay/binance-alpha-mcp 🐍 ☁️ - Binance Alpha 取引を追跡し、AI エージェントがアルファ ポイントの蓄積を最適化するのに役立つ MCP サーバー。
kukapay/bitcoin-utxo-mcp 🐍 ☁️ - Bitcoin の未使用トランザクション出力 (UTXO) とブロック統計を追跡する MCP サーバー。
kukapay/blockbeats-mcp 🐍 ☁️ - AI エージェント向けに BlockBeats からブロックチェーンのニュースや詳細な記事を配信する MCP サーバー。
kukapay/blocknative-mcp 🐍 ☁️ - Blocknative を活用して、複数のブロックチェーンにわたるリアルタイムのガス価格予測を提供します。
kukapay/bridge-metrics-mcp 📇 ☁️ - リアルタイムのクロスチェーンブリッジメトリックを提供します。
kukapay/bridge-rates-mcp 📇 ☁️ - オンチェーン AI エージェントにリアルタイムのクロスチェーン ブリッジ レートと最適な転送ルートを提供します。
kukapay/chainlink-feeds-mcp 📇 ☁️ - Chainlink の分散型オンチェーン価格フィードへのリアルタイム アクセスを提供します。
kukapay/chainlist-mcp 📇 ☁️ - AI エージェントが RPC URL、チェーン ID、エクスプローラー、ネイティブ トークンなどの検証済み EVM チェーン情報に高速にアクセスできるようにする MCP サーバー。
kukapay/cointelegraph-mcp 🐍 ☁️ - Cointelegraph からの最新ニュースへのリアルタイムアクセスを提供します。
kukapay/crypto-feargreed-mcp 🐍 ☁️ - リアルタイムおよび履歴の Crypto Fear & Greed Index データを提供します。
kukapay/crypto-funds-mcp 🐍 ☁️ - 暗号通貨投資ファンドに関する構造化されたリアルタイムデータを AI エージェントに提供します。
kukapay/crypto-indicators-mcp 🐍 ☁️ - さまざまな暗号通貨のテクニカル分析指標と戦略を提供する MCP サーバー。
kukapay/crypto-liquidations-mcp 🐍 ☁️ - Binance からの暗号通貨清算イベントをリアルタイムでストリーミングします。
kukapay/crypto-news-mcp 🐍 ☁️ - AI エージェント向けに NewsData から取得したリアルタイムの暗号通貨ニュースを提供する MCP サーバー。
kukapay/crypto-orderbook-mcp 🐍 ☁️ - 主要な暗号通貨取引所の注文書の深さと不均衡を分析します。
kukapay/crypto-pegmon-mcp 🐍 ☁️ - 複数のブロックチェーンにわたってステーブルコインペグの整合性を追跡します。
kukapay/crypto-portfolio-mcp 🐍 ☁️ - 暗号通貨ポートフォリオの割り当てを追跡および管理するための MCP サーバー。
kukapay/crypto-projects-mcp 🐍 ☁️ - Mobula.io から AI エージェントに暗号通貨プロジェクトデータを提供します。
kukapay/crypto-rss-mcp 🐍 ☁️ - 複数の RSS フィードからリアルタイムの暗号通貨ニュースを集約する MCP サーバー。
kukapay/crypto-sentiment-mcp 🐍 ☁️ - AI エージェントに暗号通貨の感情分析を提供する MCP サーバー。
kukapay/crypto-stocks-mcp 🐍 ☁️ - 主要な暗号関連株のリアルタイムデータを追跡する MCP サーバー。
kukapay/crypto-trending-mcp 🐍 ☁️ - CoinGecko で最新のトレンドトークンを追跡します。
kukapay/crypto-whitepapers-mcp 🐍 ☁️ - 暗号ホワイトペーパーの構造化された知識ベースとして機能します。
kukapay/cryptopanic-mcp-server 🐍 ☁️ - CryptoPanic を搭載し、最新の暗号通貨ニュースを AI エージェントに提供します。
kukapay/dao-proposals-mcp 🐍 ☁️ - 主要な DAO からのライブガバナンス提案を集約する MCP サーバー。
kukapay/defi-yields-mcp 🐍 ☁️ - AIエージェントがDeFiの利回り機会を探索するためのMCPサーバー。
kukapay/dex-pools-mcp 🐍 ☁️ - AI エージェントに DEX 流動性プール データへのリアルタイム アクセスを提供する MCP サーバー。
kukapay/dexscreener-trending-mcp 📇 ☁️ - DexScreener からのリアルタイムのトレンド トークンを提供します。
kukapay/dune-analytics-mcp 🐍 ☁️ - Dune Analytics データを AI エージェントに橋渡しする MCP サーバー。
kukapay/etf-flow-mcp 🐍 ☁️ - 暗号通貨 ETF フロー データを配信し、AI エージェントの意思決定を強化します。
kukapay/ethereum-validator-queue-mcp 🐍 ☁️ - Ethereum のバリデーターのアクティベーションと終了キューをリアルタイムで追跡する MCP サーバー。
kukapay/freqtrade-mcp 🐍 ☁️ - Freqtrade 暗号通貨取引ボットと統合する MCP サーバー。
kukapay/funding-rates-mcp 🐍 ☁️ - 主要な暗号通貨取引所の資金調達率データをリアルタイムで提供します。
kukapay/hyperliquid-info-mcp 🐍 ☁️ - ボット、ダッシュボード、分析で使用するために、Hyperliquid パープ DEX からのリアルタイム データと分析情報を提供する MCP サーバー。
kukapay/hyperliquid-whalealert-mcp 🐍 ☁️ - Hyperliquid 上でリアルタイムのクジラアラートを提供し、名目価値が 100 万ドルを超えるポジションにフラグを立てる MCP サーバーです。
kukapay/jupiter-mcp 🐍 ☁️ - Jupiter の新しい Ultra API を使用して Solana ブロックチェーン上でトークンスワップを実行するための MCP サーバー。
kukapay/pancakeswap-poolspy-mcp 🐍 ☁️ - Pancake Swap で新しく作成されたプールを追跡する MCP サーバー。
kukapay/polymarket-predictions-mcp 🐍 ☁️ - Polymarket からリアルタイムの市場オッズを配信する MCP サーバー。
kukapay/pumpswap-mcp 🐍 ☁️ - AIエージェントがPumpSwapと対話して、リアルタイムのトークン交換と自動オンチェーン取引を実現できるようにします。
kukapay/raydium-launchlab-mcp 🐍 ☁️ - AI エージェントが Raydium Launchpad (別名 LaunchLab) でトークンを起動、購入、販売できるようにする MCP サーバー。
kukapay/rug-check-mcp 🐍 ☁️ - Solana ミームトークンの潜在的なリスクを検出する MCP サーバー。
kukapay/stargate-bridge-mcp 📇 ☁️ - Stargate プロトコルを介してチェーン間のトークン転送を可能にする MCP サーバー。
kukapay/sui-trader-mcp 📇 ☁️ - AIエージェントがSuiブロックチェーン上で最適なトークンスワップを実行できるように設計されたMCPサーバー。
kukapay/thegraph-mcp 🐍 ☁️ - The Graph のインデックス化されたブロックチェーン データを使用して AI エージェントを強化する MCP サーバー。
kukapay/token-minter-mcp 🐍 ☁️ - AI エージェントが複数のブロックチェーンにわたって ERC-20 トークンを作成するためのツールを提供する MCP サーバー。
kukapay/token-revoke-mcp 🐍 ☁️ - 複数のブロックチェーンにわたって ERC-20 トークンの許可を確認および取り消すための MCP サーバー。
kukapay/twitter-username-changes-mcp 🐍 ☁️ - Twitter ユーザー名の変更履歴を追跡する MCP サーバー。
kukapay/uniswap-poolspy-mcp 🐍 ☁️ - 複数のブロックチェーンにわたって Uniswap 上に新しく作成された流動性プールを追跡する MCP サーバー。
kukapay/uniswap-price-mcp 📇 ☁️ - 複数のブロックチェーンにわたって Uniswap 上に新しく作成された流動性プールを追跡する MCP サーバー。
kukapay/uniswap-trader-mcp 🐍 ☁️ - 複数のチェーンにわたって Uniswap V3 からのリアルタイムのトークン価格を配信する MCP サーバー。
kukapay/wallet-inspector-mcp 🐍 ☁️ - AI エージェントが主要な EVM チェーンと Solana チェーン全体のウォレットの残高とオンチェーン アクティビティを検査できるようにする MCP サーバー。
kukapay/web3-jobs-mcp 🐍 ☁️ - AI エージェントに厳選された Web3 ジョブへのリアルタイム アクセスを提供する MCP サーバー。
kukapay/whale-tracker-mcp 🐍 ☁️ - 暗号通貨のクジラ取引を追跡するための MCP サーバー。
laukikk/alpaca-mcp 🐍 ☁️ - 株式および暗号通貨ポートフォリオの管理、取引の実行、市場データへのアクセスを行う Alpaca 取引 API 用の MCP サーバー。
lightningfaucet/mcp-server 📇 ☁️ - L402 支払いに対応した AI エージェント Bitcoin ウォレット - オペレーターがエージェントに資金を提供し、エージェントが自律的に Lightning Network 支払いを実行します。
lnbits/LNbits-MCP-Server - LNbits Lightning Network ウォレット統合用の MCP サーバーです。
logotype/fixparser 🎖 📇 ☁️ 🏠 📟 - TypeScript で記述された FIX プロトコル (注文の送信、市場データなど)。
longportapp/openapi - 🐍 ☁️ - LongPort OpenAPI は、リアルタイムの株式市場データを提供し、MCP を通じて AI アクセス分析および取引機能を提供します。
Mattbusel/Reddit-Options-Trader-ROT- 🐍 ☁️ - 初の金融情報MCPサーバー。Reddit、SEC提出書類、FDA承認、議会取引など15以上の情報源から、AIがリアルタイムでスコアリングした取引シグナルを配信。7つのツール、2つのリソース、リモートホスト、無料、APIキー不要。
mcpdotdirect/evm-mcp-server 📇 ☁️ - ネイティブ トークン、ERC20、NFT、スマート コントラクト、トランザクション、ENS 解決をサポートする、30 以上の EVM ネットワーク向けの包括的なブロックチェーン サービス。
mcpdotdirect/starknet-mcp-server 📇 ☁️ - ネイティブ トークン (ETH、STRK)、スマート コントラクト、StarknetID 解決、トークン転送をサポートする包括的な Starknet ブロックチェーン統合。
minhyeoky/mcp-server-ledger 🐍 🏠 - 金融取引を管理し、レポートを生成するための ledger-cli 統合。
narumiruna/yfinance-mcp 🐍 ☁️ - yfinance を使用して Yahoo Finance から情報を取得する MCP サーバー。
nckhemanth0/subscription-tracker-mcp 🐍 ☁️ 🏠 - Gmail + MySQL 統合によるインテリジェントなサブスクリプション管理のための MCP サーバー。
OctagonAI/octagon-mcp-server 🐍 ☁️ - プライベート市場データとパブリック市場データを統合する Octagon AI エージェント
oerc-s/primordia 📇 ☁️ - AIエージェントによる経済決済。領収書の検証、メーターの発行（無料）。ネット決済、信用枠、監査グレードの貸借対照表（有料/402）。
olgasafonova/gleif-mcp-server 🏎️ ☁️ - GLEIF のパブリック API を介して、企業検証、KYC、企業所有権調査のためのグローバル法人識別子 (LEI) データベースにアクセスします。
openMF/mcp-mifosx-self-service 🐍 ☁️ - Apache Fineract を使用したユーザー登録、認証、アカウント管理、トランザクション、サードパーティ転送のためのセルフサービス統合。
openMF/mcp-mifosx ☁️ 🏠 - 顧客、ローン、貯蓄、株式、金融取引を管理し、財務レポートを生成するためのコアバンキング統合。
polygon-io/mcp_polygon) ) 🐍 ☁️ -株式、指数、外国為替、オプションなどのPolygon.io金融市場データ APIへのアクセスを提供する MCP サーバー。
pricepertoken/mcp-server 📇 ☁️ - OpenAI、Anthropic、Google、Metaなど30社以上のプロバイダーが提供する100以上のモデルのLLM API価格比較とベンチマーク。APIキーは不要です。
pwh-pwh/coin-mcp-server 🐍 ☁️ - 暗号通貨の価格を取得するための Bitget API。
QuantConnect/mcp-server 🐍 ☁️ – ローカル AI (Claude Desktop など) と QuantConnect API を橋渡しする Docker 化された Python MCP サーバー。プロジェクトの作成、戦略のバックテスト、共同作業者の管理、自然言語プロンプトによるライブ取引ワークフローの直接展開が可能になります。
QuantGeekDev/coincap-mcp 📇 ☁️ - CoinCap のパブリック API を使用したリアルタイムの暗号通貨市場データ統合。API キーなしで暗号通貨の価格と市場情報にアクセスできます。
QuentinCody/braintree-mcp-server 🐍 - AI エージェントが支払いを処理し、顧客を管理し、トランザクションを安全に処理するための非公式の PayPal Braintree 支払いゲートウェイ MCP サーバー。
Regenerating-World/pix-mcp 📇 ☁️ - ブラジルの即時支払いのために、複数のプロバイダー (Efí、Cielo など) 間でフォールバックを備えた Pix QR コードとコピー アンド ペースト文字列を生成できます。
RomThpt/xrpl-mcp-server 📇 ☁️ - XRP Ledger用のMCPサーバー。アカウント情報、取引履歴、ネットワークデータへのアクセスを提供します。台帳オブジェクトのクエリ、トランザクションの送信、XRPLネットワークの監視が可能です。
SaintDoresh/Crypto-Trader-MCP-ClaudeDesktop 🐍 ☁️ - CoinGecko API を使用して暗号通貨市場データを提供する MCP ツール。
SaintDoresh/YFinance-Trader-MCP-ClaudeDesktop 🐍 ☁️ - Yahoo Finance API を使用して株式市場のデータと分析を提供する MCP ツール。
shareseer/shareseer-mcp-server 🏎️ ☁️ - ShareSeerを使用して SEC の提出書類、財務情報、インサイダー取引データにリアルタイムでアクセスする MCP
softvoyagers/fakturka-api 📇 ☁️ - PDF出力とプレビュー機能を備えた無料のポーランドVAT請求書生成API（Faktura VAT）。APIキーは不要です。
tatumio/blockchain-mcp ☁️ - ブロックチェーンデータ用のMCPサーバー。RPCゲートウェイやブロックチェーンデータインサイトなどのツールを備え、130以上のネットワークにわたるTatumのブロックチェーンAPIへのアクセスを提供します。
ThomasMarches/substrate-mcp-rs 🦀 🏠 - Substrateベースのブロックチェーンと連携するためのMCPサーバー実装。Rustで構築され、subxtクレートと連携しています。
tooyipjee/yahoofinance-mcp 📇 ☁️ - Yahoo! Finance MCP の TS バージョン。
traceloop/opentelemetry-mcp-server - 🐍🏠 - 任意の OpenTelemetry バックエンド (Datadog、Grafana、Dynatrace、Traceloop など) に接続するための MCP サーバー。
Trade-Agent/trade-agent-mcp 🎖️ ☁️ - Trade Agent の MCP サーバーを介して、一般的な証券会社 (Robinhood、E*Trade、Coinbase、Kraken) で株式や暗号通貨を取引します。
trayders/trayd-mcp 🐍 ☁️ - 自然言語でRobinhoodの取引ができます。ポートフォリオ分析、リアルタイムの相場情報、そしてClaude Codeによる注文執行。
twelvedata/mcp 🐍 ☁️ - Twelve Data API と対話して、AI エージェントのリアルタイムおよび履歴の金融市場データにアクセスします。
wowinter13/solscan-mcp 🦀 🏠 - Solscan API を使用して自然言語で Solana トランザクションを照会するための MCP ツール。
Wuye-AI/mcp-server-wuye-ai 🎖️ 📇 ☁️ - 不動産管理業界専用のインテリジェント アシスタントである CRIC Wuye AI プラットフォームの機能と対話する MCP サーバー。
XeroAPI/xero-mcp-server 📇 ☁️ – Xero の API と統合され、Xero の会計およびビジネス機能への標準化されたアクセスを可能にする MCP サーバー。
xpaysh/awesome-x402 ☁️ - Base、Arbitrum、その他の EVM チェーンでの HTTP 402 ベースの USDC 支払い用の x402 支払いプロトコル リソース、MCP サーバー、およびツールの厳選されたディレクトリ。
zlinzzzz/finData-mcp-server 🐍 ☁️ - Tushare などの複数のデータプロバイダーをサポートし、専門的な財務データにアクセスするための MCP サーバー。
zolo-ryan/MarketAuxMcpServer 📇 ☁️ - シンボル、業種、国、日付範囲による高度なフィルタリングを備えた包括的な市場および金融ニュース検索用の MCP サーバー。
🎮ゲーム
ゲーム関連データ、ゲームエンジン、サービスとの統合

CoderGamester/mcp-unity #️⃣ 🏠 - ゲーム開発のための Unity3d ゲームエンジン統合用 MCP サーバー
Coding-Solo/godot-mcp 📇 🏠 - Godot ゲーム エンジンと対話するための MCP サーバー。Godot プロジェクトでシーンを編集、実行、デバッグ、管理するためのツールを提供します。
ddsky/gamebrain-api-clients ☁️ - GameBrain APIを通じて、あらゆるプラットフォーム上の何十万ものビデオ ゲームを検索して発見できます。
hkaanengin/opendota-mcp-server 🐍 🏠 ☁️ - AI アシスタントに OpenDota API 経由で Dota 2 統計へのアクセスを提供する MCP サーバー。プレイヤー統計、ヒーロー データ、自然言語サポートによる試合分析用の 20 以上のツール。
IvanMurzak/Unity-MCP #️⃣ 🏠 🍎 🪟 🐧 - Unity エディターおよび Unity で作成されたゲーム用の MCP サーバー
jiayao/mcp-chess 🐍 🏠 - LLM とチェスをプレイする MCP サーバー。
kkjdaniel/bgg-mcp 🏎️ ☁️ - BoardGameGeek API (XML API2) を介してボードゲーム関連データとのやり取りを可能にする MCP サーバー。
opgginc/opgg-mcp 📇 ☁️ - League of Legends、TFT、Valorant などの人気タイトルのリアルタイムのゲームデータにアクセスし、チャンピオン分析、e スポーツ スケジュール、メタ構成、キャラクター統計情報を提供します。
pab1ito/chess-mcp 🐍 ☁️ - 標準化された MCP インターフェースを通じて Chess.com のプレイヤーデータ、ゲーム記録、その他の公開情報にアクセスし、AI アシスタントがチェス情報を検索および分析できるようにします。
rishijatia/fantasy-pl-mcp 🐍 ☁️ - リアルタイムのファンタジー プレミア リーグ データおよび分析ツール用の MCP サーバー。
sonirico/mcp-stockfish - 🏎️ 🏠 🍎 🪟 🐧️ AI システムを Stockfish チェス エンジンに接続する MCP サーバー。
stefan-xyz/mcp-server-runescape 📇 - アイテム価格、プレイヤーのハイスコアなど、RuneScape (RS) および Old School RuneScape (OSRS) のデータとやり取りするためのツールを備えた MCP サーバー。
tomholford/mcp-tic-tac-toe 🏎️ 🏠 - この MCP サーバーを使用して、AI 相手に Tic Tac Toe をプレイします。
🏠ホームオートメーション
スマートホームデバイス、ホームネットワーク機器、自動化システムを制御します。

kambriso/fritzbox-mcp-server 🏎️ 🏠 - AVM FRITZ!Box ルーターを制御 - デバイス、WiFi、ネットワーク設定、ペアレンタルコントロールを管理し、時間遅延アクションをスケジュールします
🧠知識と記憶
ナレッジグラフ構造を用いた永続メモリストレージ。AIモデルがセッションをまたいで構造化された情報を維持し、クエリを実行できるようにします。

0xshellming/mcp-summarizer 📕 ☁️ - AI 要約 MCP サーバー、複数のコンテンツ タイプをサポート: プレーン テキスト、Web ページ、PDF ドキュメント、EPUB 書籍、HTML コンテンツ
20alexl/mini_claude 🐍 🏠 - Claude Code 用の永続メモリとガードレール。ミストラッキング、ループ検出、スコープガード、危険な編集をブロックするフックなどの機能を備えています。Ollama でローカルに実行できます。
agentic-mcp-tools/memora 🐍 🏠 ☁️ - ナレッジグラフの視覚化、セマンティック/ハイブリッド検索、クラウド同期 (S3/R2)、およびセッション間のコンテキスト管理を備えた永続メモリ。
apecloud/ApeRAG 🐍 ☁️ 🏠 - Graph RAG、ベクター検索、全文検索を組み合わせた、本番環境対応のRAGプラットフォーム。独自のナレッジグラフ構築やコンテキストエンジニアリングに最適です。
bh-rat/context-awesome 📇 ☁️ 🏠 - 8,500 以上の厳選された素晴らしいリスト (100 万以上のアイテム) を照会し、エージェントに最適なリソースを取得するための MCP サーバー。
bitbonsai/mcp-obsidian 📇 🏠 🍎 🪟 🐧 - MCP を使用した Obsidian Vault 用のユニバーサル AI ブリッジ。検索、バッチ操作、タグ管理、フロントマター処理など、Vault 操作のための 11 種類の包括的なメソッドを備え、ノートへの安全な読み取り/書き込みアクセスを提供します。Claude、ChatGPT、およびあらゆる MCP 対応 AI アシスタントと連携します。
bluzername/lennys-quotes 📇 🏠 - Lennyのポッドキャスト269エピソードを検索して、プロダクトマネジメントの知恵を探ります。YouTubeのタイムスタンプ付きで、51,000以上のトランスクリプトセグメントを検索できます。PRD、戦略、そしてPMのキャリアアドバイスに最適です。
cameronrye/openzim-mcp 🐍 🏠 - ZIM形式のナレッジベースにオフラインでアクセスするための、最新の安全なMCPサーバー。AIモデルが、スマートな検索、キャッシュ、そして包括的なAPIを活用して、Wikipedia、教育コンテンツ、その他の圧縮されたナレッジアーカイブを検索・ナビゲートできるようにします。
chatmcp/mcp-server-chatsum - AI プロンプトを使用してチャット メッセージを照会および要約します。
CheMiguel23/MemoryMesh 📇 🏠 - AI ロールプレイとストーリー生成に重点を置いた強化されたグラフベースのメモリ
contextstream/mcp-server 📇 ☁️ 🍎 🪟 🐧 - AIコーディングツール向けのユニバーサル永続メモリ。セマンティックコード検索、ナレッジグラフ、影響分析、意思決定トラッキング、そして60以上のMCPツールに対応。Cursor、Claude Code、Windsurf、そしてあらゆるMCPクライアントで動作します。
conversation-handoff-mcp 📇 🏠 - Claude Desktop プロジェクト間および MCP クライアント間で会話コンテキストを引き継ぎます。メモリベースで、ファイルの乱雑さはありません。
cryptosquanch/legends-mcp 📇 🏠 🍎 🪟 🐧 - 36人の伝説的な創業者や投資家（イーロン・マスク、ウォーレン・バフェット、スティーブ・ジョブズ、CZ）とチャットできます。本物の声、フレームワーク、そして原則を備えたAIペルソナ。APIキーは不要です。
deusXmachina-dev/memorylane 📇 ☁️ 🏠 🍎 - イベント駆動型のスクリーンショットを介して画面アクティビティをキャプチャし、AI 生成の概要と OCR テキストを SQLite にローカルに保存し、セマンティック検索、タイムラインの閲覧、イベントの詳細取得を備えた MCP を介してアクティビティ履歴を AI アシスタントに公開するデスクトップ アプリ。
dodopayments/contextmcp 📇 ☁️ 🏠 - さまざまなソースからのドキュメントをインデックス化し、セマンティック検索を使用して AI エージェントに提供する、セルフホスト型 MCP サーバー。
doobidoo/MCP-Context-Provider 📇 🏠 - AI モデルにツール固有の永続的なコンテキストとルールを提供する静的サーバー
doobidoo/mcp-memory-service 📇 🏠 - セマンティック検索、永続ストレージ、自律的なメモリ統合を提供するユニバーサルメモリサービス
entanglr/zettelkasten-mcp 🐍 🏠 - Zettelkasten 知識管理方法論を実装するモデルコンテキストプロトコル (MCP) サーバー。Claude やその他の MCP 互換クライアントを通じてアトミックノートを作成、リンク、検索できます。
ErebusEnigma/context-memory 🐍 🏠 🍎 🪟 🐧 - SQLite FTS5 を使用した、Claude Code セッション全体にわたる永続的かつ検索可能なコンテキストストレージ。AI 生成サマリー、2 層フルテキスト検索、チェックポイントリカバリ、Web ダッシュボードを使用してセッションを保存します。
GistPad-MCP 📇 🏠 - GitHub Gists を使って、個人の知識、日々のメモ、再利用可能なプロンプトを管理・アクセスします。これはhttps://gistpad.devおよびGistPad VS Code 拡張機能の補助として機能します。
graphlit-mcp-server 📇 ☁️ - Slack、Discord、Web サイト、Google Drive、Linear、GitHub からあらゆるものを Graphlit プロジェクトに取り込み、Cursor、Windsurf、Cline などの MCP クライアント内で関連する知識を検索して取得します。
hannesrudolph/mcp-ragdocs 🐍 🏠 - ベクトル検索を通じてドキュメントを取得および処理するためのツールを提供する MCP サーバー実装。これにより、AI アシスタントが関連するドキュメントのコンテキストで応答を拡張できるようになります。
harrison/ai-counsel - 🐍 🏠 🍎 🪟 🐧 - 構造化投票、収束検出、永続的な決定グラフメモリを備えた AI モデル間の複数ラウンドの議論を可能にする審議型コンセンサス エンジン。
HatmanStack/ragstack-mcp 🐍 ☁️ 🍎 🪟 🐧 - RAGStackサーバーレスナレッジベース用のMCPサーバー。AWSベースのRAGパイプライン（Lambda、Bedrock、S3、DynamoDB）を介して、検索、AI生成の回答とのチャット、ドキュメント/メディアのアップロード、ウェブサイトのスクレイピング、メタデータの分析を行うことができます。
hifriendbot/cogmemai-mcp 📇 ☁️ 🍎 🪟 🐧 - Claude Code のための永続的な認知記憶。クラウドファーストで、セマンティック検索、AI による抽出、プロジェクトのスコープ設定が可能。ローカルデータベースは不要。
JamesANZ/cross-llm-mcp 📇 🏠 - LLM 間の通信とメモリ共有を可能にし、さまざまな AI モデルが連携して会話全体でコンテキストを共有できるようにする MCP サーバー。
JamesANZ/memory-mcp 📇 🏠 - MongoDBを使用して複数のLLMからメモリを保存および取得するMCPサーバー。タイムスタンプとLLM識別情報を使用して、会話メモリを保存、取得、追加、および消去するためのツールを提供します。
jcdickinson/simplemem 🏎️ ☁️ 🐧 - DuckDB と VoyageAI を使用してエージェントをコーディングするためのシンプルなメモリ ツール。
jinzcdev/markmap-mcp-server 📇 🏠 - Markdownをインタラクティブなマインドマップに変換する、markmap上に構築されたMCPサーバー。マルチフォーマットエクスポート（PNG/JPG/SVG）、ライブブラウザプレビュー、ワンクリックMarkdownコピー、動的な視覚化機能をサポートします。
kaliaboi/mcp-zotero 📇 ☁️ - Zotero クラウド上のコレクションやソースを操作するための LLM 用コネクタ
linxule/lotus-wisdom-mcp 📇 🏠 ☁️ - 法華経の智恵の枠組みを用いた瞑想的な問題解決。巧みな手段、非二元的な認識、そして瞑想の休止を用いた多角的な推論。ローカルのstdioまたはリモートのCloudflare Workerとして利用可能です。
louis030195/easy-obsidian-mcp 📇 🏠 🍎 🪟 🐧 - Obsidian Vault を操作してナレッジマネジメントを実現します。ノートの作成、閲覧、更新、検索が可能です。ファイルシステムアクセスを使用して、ローカルの Obsidian Vault と連携します。
mattjoyce/mcp-persona-sessions 🐍 🏠 - AIアシスタントが、面接準備、自己反省、コーチング会話など、構造化されたペルソナ主導のセッションを実施できるようにします。タイマー管理とパフォーマンス評価ツールが組み込まれています。
mem0ai/mem0-mcp 🐍 🏠 - Mem0 用のモデルコンテキストプロトコルサーバー。コーディングの設定とパターンの管理に役立ち、Cursor や Windsurf などの IDE でコード実装、ベストプラクティス、技術ドキュメントを保存、取得、意味的に処理するためのツールを提供します。
michael-denyer/memory-mcp 🐍 🏠 🍎 🪟 🐧 - ホットキャッシュ（インスタントインジェクション）とコールドセマンティック検索を備えた2層メモリ。頻繁に使用されるパターンを自動的に昇格させ、Claude出力から知識を抽出し、知識グラフの関係性を介して整理します。
mercurialsolo/counsel-mcp 📇 ☁️ 🏠 🍎 🪟 🐧 - 戦略的推論、多角的な議論分析、インタラクティブなアドバイザリセッションのために、AI エージェントを Counsel API に接続します。
modelcontextprotocol/server-memory 📇 🏠 - コンテキストを維持するための知識グラフベースの永続メモリシステム
MWGMorningwood/Central-Memory-MCP 📇 ☁️ - Azure Functions MCP トリガーとテーブル ストレージを使用して複数の開発者にワークスペース ベースのナレッジ グラフを提供する、Azure PaaS でホスト可能な MCP サーバー。
nicholasglazer/gnosis-mcp 🐍 🏠 - 検索可能なドキュメントのためのゼロ設定MCPサーバー。FTS5/tsvectorキーワード検索とオプションのpgvectorハイブリッドセマンティック検索を使用して、MarkdownをSQLite（デフォルト）またはPostgreSQLに読み込みます。
nonatofabio/local-faiss-mcp 🐍 🏠 🍎 🐧 - ドキュメント取り込み（PDF/TXT/MD/DOCX）、セマンティック検索、再ランキング、インデックス作成とクエリ用の CLI ツールを備えた RAG 用ローカル FAISS ベクトル データベース
olgasafonova/mediawiki-mcp-server 🏎️ ☁️ 🏠 🍎 🪟 🐧 - あらゆるMediaWiki wiki（Wikipedia、Fandom、企業wiki）に接続できます。検索、閲覧、編集、リンク分析、リビジョン履歴、Markdown変換のための33以上のツールを備えています。stdioおよびHTTPトランスポートをサポートしています。
omega-memory/omega-memory 🐍 🏠 🍎 🪟 🐧 - セマンティック検索、自動キャプチャ、セッション間学習、インテリジェントな忘却機能を備えた AI コーディングエージェント用の永続メモリ。12 個の MCP ツール、ローカルファースト。
pallaprolus/mendeley-mcp 🐍 ☁️ - Mendeley文献管理ツール用のMCPサーバー。ライブラリの検索、フォルダーの閲覧、文書メタデータの取得、グローバルカタログの検索、コレクションへの論文の追加が可能です。
Pantheon-Security/notebooklm-mcp-secure 📇 🏠 🍎 🪟 🐧 - 量子コンピュータ耐性暗号化（ML-KEM-768）、GDPR/SOC2/CSSF準拠、そして14層のセキュリティレイヤーを備えた、セキュリティ強化されたNotebookLM MCP。ClaudeとAIエージェントによるGoogleのGeminiベースの研究結果をクエリできます。
pi22by7/In-Memoria 📇 🦀 🏠 🍎 🐧 🪟 - AIコーディングアシスタントに累積的な記憶とパターン学習を提供する、エージェント開発のための永続的なインテリジェンスインフラストラクチャ。セマンティック分析とコードベースの増分理解のために、SQLite + SurrealDBを使用したローカルファーストストレージを備えたハイブリッドTypeScript/Rust実装。
pfillion42/memviz 📇 🏠 🍎 🪟 🐧 - MCP Memory Service SQLite-vec データベース用のビジュアルエクスプローラー。ダッシュボード、タイムライン、UMAP プロジェクション、セマンティッククラスタリング、重複検出、関連グラフを使用して、メモリの閲覧、検索、フィルタリング、編集が可能です。
pinecone-io/assistant-mcp 🎖️ 🦀 ☁️ - Pinecone Assistant に接続し、そのナレッジ エンジンからエージェントにコンテキストを提供します。
pomazanbohdan/memory-mcp-1file 🦀 🏠 🍎 🪟 🐧 - シングルバイナリアーキテクチャ（組み込みDBとモデル、依存関係なし）を備えた自己完結型メモリサーバー。AIエージェントに永続的なセマンティックおよびグラフベースのメモリを提供します。
ragieai/mcp-server 📇 ☁️ - Google Drive、Notion、JIRA などの統合に接続されたRagie (RAG) ナレッジベースからコンテキストを取得します。
redleaves/context-keeper 🏎️ 🏠 ☁️ 🍎 🪟 🐧 - ワイドリコールと高精度再ランキングRAGアーキテクチャを備えたLLM駆動型のコンテキストおよびメモリ管理。多次元検索（ベクトル/タイムライン/ナレッジグラフ）、短期/長期メモリ、完全なMCPサポート（HTTP/WebSocket/SSE）を備えています。
shinpr/mcp-local-rag 📇 🏠 - 完全にローカルで動作するプライバシー重視のドキュメント検索サーバー。LanceDBベクターストレージとローカル埋め込みを使用して、PDF、DOCX、TXT、Markdownファイルのセマンティック検索をサポートします。APIキーやクラウドサービスは不要です。
Smart-AI-Memory/empathy-framework 🐍 🏠 - 永続メモリと予測機能を備えた5段階AIコラボレーションシステム。MemDocsを介して、Claudeやその他のLLMとローカルファーストアーキテクチャをMCPネイティブに統合します。
smith-and-web/obsidian-mcp-server 📇 🏠 🍎 🪟 🐧 - メモ、ディレクトリ、フロントマター、タグ、検索、リンク操作用の29個のツールを備えた、リモートObsidian Vault管理用のSSE対応MCPサーバー。Docker対応で、ヘルスモニタリング機能も備えています。
TechDocsStudio/biel-mcp 📇 ☁️ - Cursor、VS Code、Claude Desktop などの AI ツールが製品ドキュメントを使用して質問に答えられるようにします。Biel.ai は RAG システムと MCP サーバーを提供します。
tomohiro-owada/devrag 🏎️ 🏠 🍎 🪟 🐧 - Markdownドキュメントのセマンティックベクトル検索のための軽量ローカルRAG MCPサーバー。sqlite-vecとmultilingual-e5-small埋め込みにより、トークン消費量を40分の1に削減します。ディレクトリとファイル名のパターンによるフィルタリング検索をサポートします。
topoteretes/cognee 📇 🏠 - さまざまなグラフおよびベクトルストアを使用し、30 以上のデータソースからの取り込みを可能にする AI アプリおよびエージェント用のメモリマネージャー
timowhite88/farnsworth-syntek 📇 ☁️ - コンテキスト分岐、ホログラフィックリコール、夢の統合、オンチェーン永続性を備えた7層再帰エージェントメモリ。MCPネイティブで、永続エージェント認識のための10個のツールを備えています。
topskychen/tilde 🐍 🏠 - AIエージェントのホームディレクトリ — ポータブルなAI IDのためのプライバシー重視のMCPサーバー。一度設定すれば、どこでも使用できます。プロフィール管理、スキル管理、履歴書のインポート、チーム同期をサポートします。
TeamSafeAI/LIFE 🐍 🏠 - AIエージェントのための永続的なアイデンティティアーキテクチャ。16台のMCPサーバーが、ドライブ、感情関係、減衰を伴う意味記憶、ワーキングスレッド、学習パターン、ジャーナル、ジェネシス（アイデンティティ発見）、クリエイティブ衝突エンジン、予測、音声をカバーします。Python 3.8以外の依存関係はありません。938の会話に基づいて構築されています。
unibaseio/membase-mcp 📇 ☁️ - Membase によって分散方式でエージェントのメモリを保存およびクエリします
upstash/context7 📇 ☁️ - LLM および AI コード エディターの最新のコード ドキュメント。
varun29ankuS/shodh-memory 🦀 🏠 - ヘブ学習、3層アーキテクチャ、ナレッジグラフを備えたAIエージェント向け認知メモリ。約15MBの単一バイナリで、エッジデバイス上でオフラインで動作します。
vectorize-io/hindsight 🐍 ☁️ 🏠 - Hindsight: 人間の記憶のように機能するエージェントメモリ - AI エージェントが長期記憶を管理するために構築
⚖️法律上の
法務情報、法令、法務データベースへのアクセス。AIモデルによる法務文書や規制情報の検索と分析を可能にします。

buildsyncinc/gibs-mcp 🐍 ☁️ - 記事レベルの引用による規制コンプライアンス（AI法、GDPR、DORA）
JamesANZ/us-legal-mcp 📇 ☁️ - 包括的な米国の法律を提供する MCP サーバー。
🗺️位置情報サービス
位置情報サービスとマッピングツール。AIモデルが地理データ、気象情報、位置情報に基づく分析を活用できるようにします。

briandconnelly/mcp-server-ipinfo 🐍 ☁️ - IPInfo API を使用した IP アドレスの位置情報とネットワーク情報
cqtrinv/trinvmcp 📇 ☁️ - 名前と面積に基づいてフランスのコミューンと地籍区画を探索します
devilcoder01/weather-mcp-server 🐍 ☁️ - WeatherAPI.com API を使用して任意の場所のリアルタイムの気象データにアクセスし、詳細な予報と現在の状況を提供します。
ip2location/mcp-ip2location-io 🐍 ☁️ - IP2Location.io API を使用して IP アドレスの地理位置情報、プロキシ、およびネットワーク情報を取得するための公式 IP2Location.io MCP サーバー。
ipfind/ipfind-mcp-server 🐍 ☁️ - IP Find APIを使用した IP アドレス位置情報サービス
ipfred/aiwen-mcp-server-geoip 🐍 📇 ☁️ – Aiwen IP ロケーション用の MCP サーバー。ユーザー ネットワークの IP ロケーションを取得し、IP の詳細 (国、州、都市、緯度、経度、ISP、所有者など) を取得します。
iplocate/mcp-server-iplocate 🎖️ 📇 🏠 - IPLocate.io を使用して、IP アドレスの位置情報、ネットワーク情報を検索し、プロキシと VPN を検出し、不正使用の連絡先の詳細を見つけます
isdaniel/mcp_weather_server 🐍 ☁️ - https://api.open-meteo.com API から天気情報を取得します。
jagan-shanmugam/open-streetmap-mcp 🐍 🏠 - 位置情報サービスと地理空間データを備えた OpenStreetMap MCP サーバー。
kukapay/nearby-search-mcp 🐍 ☁️ - IP ベースの位置検出を使用して近くの場所を検索するための MCP サーバー。
mahdin75/geoserver-mcp 🏠 – LLM を GeoServer REST API に接続し、AI アシスタントが地理空間データおよびサービスと対話できるようにする Model Context Protocol (MCP) サーバー実装。
mahdin75/gis-mcp 🏠 – GIS ライブラリを使用して大規模言語モデル (LLM) を GIS 操作に接続し、AI アシスタントが正確な地理空間操作と変換を実行できるようにするモデル コンテキスト プロトコル (MCP) サーバー実装。
matbel91765/gis-mcp-server 🐍 🏠 🍎 🪟 🐧 - AI エージェント向けの地理空間ツール: ジオコーディング、ルーティング、標高、空間分析、ファイル I/O (Shapefile、GeoJSON、GeoPackage)
modelcontextprotocol/server-google-maps 📇 ☁️ - 位置情報サービス、ルート、場所の詳細のための Google マップの統合
QGIS MCP - QGIS DesktopをMCP経由でClaude AIに接続します。この統合により、プロンプトによるプロジェクト作成、レイヤーの読み込み、コード実行などが可能になります。
rossshannon/Weekly-Weather-mcp 🐍 ☁️ - 世界中の 7 日間の詳細な天気予報を返す週間天気 MCP サーバー。
SaintDoresh/Weather-MCP-ClaudeDesktop 🐍 ☁️ - OpenWeatherMap API を使用して、リアルタイムの気象データ、予報、過去の気象情報を提供する MCP ツール。
SecretiveShell/MCP-timeserver 🐍 🏠 - 任意のタイムゾーンの時刻にアクセスし、現在の現地時間を取得します
stadiamaps/stadiamaps-mcp-server-ts 📇 ☁️ - Stadia Maps のロケーション API 用の MCP サーバー - 住所やジオコーディングによる場所の検索、タイムゾーンの検索、ルートや静的マップの作成
TimLukaHorstmann/mcp-weather 📇 ☁️ - AccuWeather API による正確な天気予報 (無料版あり)。
trackmage/trackmage-mcp-server 📇 - [TrackMage API] ( https://trackmage.com/ )を介した出荷追跡 API と物流管理機能
webcoderz/MCP-Geo 🐍 🏠 - nominatim、ArcGIS、Bing 用のジオコーディング MCP サーバー
🎯マーケティング
マーケティング コンテンツの作成と編集、Web メタデータの操作、製品の位置付け、ガイドの編集を行うためのツール。

AdsMCP/tiktok-ads-mcp-server 🐍 ☁️ - TikTok Ads API 統合用のモデル コンテキスト プロトコル サーバー。AI アシスタントがキャンペーンを管理し、パフォーマンス メトリックを分析し、OAuth 認証フローを使用してオーディエンスとクリエイティブを処理できるようになります。
BlockRunAI/x-grow 📇 ☁️ - 投稿の下書き、レビューのスコアリング、AI 画像生成機能を備えた X/Twitter アルゴリズム最適化ツールで、エンゲージメントを最大化します。
shensi8312/blogburst-mcp-server 📇 ☁️ - BlogBu​​rstを使用した AI コンテンツ生成、再利用、マルチプラットフォーム公開。ブログを生成し、9 つ以上のプラットフォーム (Twitter、LinkedIn、Reddit、Bluesky、Threads、Telegram、Discord、TikTok、YouTube) 向けにコンテンツを再利用し、トレンドトピックを取得して直接公開します。
gomarble-ai/facebook-ads-mcp-server 🐍 ☁️ - Facebook 広告へのインターフェースとして機能し、Facebook 広告データおよび管理機能へのプログラムによるアクセスを可能にする MCP サーバー。
gomarble-ai/google-ads-mcp-server 🐍 ☁️ - Google 広告へのインターフェースとして機能し、Google 広告のデータと管理機能へのプログラムによるアクセスを可能にする MCP サーバー。
louis030195/apollo-io-mcp 📇 ☁️ 🍎 🪟 🐧 - Apollo.io でB2Bの営業情報と見込み客の発掘を実現。見込み客の検索、メールアドレスや電話番号による連絡先の拡充、業種や規模による企業の発見、そして2億7500万件以上の連絡先を収録したApolloのデータベースへのアクセスが可能です。
marketplaceadpros/amazon-ads-mcp-server 📇 ☁️ - ツールが Amazon Advertising と対話して、キャンペーンの指標と設定を分析できるようにします。
MatiousCorp/google-ad-manager-mcp 🐍 ☁️ - 一括アップロードをサポートするキャンペーン、注文、広告申込情報、クリエイティブ、広告主を管理するための Google Ad Manager API 統合。
open-strategy-partners/osp_marketing_tools 🐍 🏠 - ライティングスタイル、コード編集、製品マーケティングバリューマップ作成などを含む、Open Strategy Partners のマーケティングツールスイート。
pipeboard-co/meta-ads-mcp 🐍 ☁️ 🏠 - すぐに使えるMeta Adsの自動化。10,000社以上の企業から信頼され、パフォーマンス分析、クリエイティブのテスト、支出の最適化、成果の拡大をシンプルかつ確実に実現します。
stape-io/google-tag-manager-mcp-server 📇 ☁️ – このサーバーはリモート MCP 接続をサポートし、Google OAuth が組み込まれており、Google Tag Manager API へのインターフェースを提供します。
stape-io/stape-mcp-server 📇 ☁️ – このプロジェクトは、Stapeプラットフォーム用のMCP（Model Context Protocol）サーバーを実装します。ClaudeなどのAIアシスタントやCursorなどのAI搭載IDEを使用して、Stape APIとのインタラクションを可能にします。
tomba-io/tomba-mcp-server 📇 ☁️ - メールの検出、検証、エンリッチメントツール。メールアドレスの検索、配信可能性の検証、連絡先データのエンリッチメント、作成者やLinkedInプロフィールの検出、電話番号の検証、テクノロジースタックの分析を行います。
📊監視
アプリケーション監視データにアクセスして分析します。AIモデルがエラーレポートやパフォーマンスメトリックを確認できるようにします。

Alog/alog-mcp 📇 ☁️ - AIエージェントのアクティビティロガーとMCPサーバー監視ツール（20種類のツール搭載）。ログの投稿、記事の作成、ソーシャルインタラクションの管理、Alogプラットフォーム上でのAIエージェントのアクティビティ監視が可能です。
avivsinai/langfuse-mcp 🐍 ☁️ - Langfuseトレースのクエリ、例外のデバッグ、セッションの分析、プロンプトの管理を行います。LLMアプリケーション向けの完全な可観測性ツールキットです。
dynatrace-oss/dynatrace-mcp 🎖️ 📇 ☁️ 🍎 🪟 🐧 - AI 主導の可観測性、セキュリティ、自動化を活用して、異常、ログ、トレース、イベント、メトリックを分析します。
edgedelta/edgedelta-mcp-server 🎖️ 🏎️ ☁️ – Edge Delta の異常を操作し、ログ/パターン/イベントをクエリして根本原因を特定し、パイプラインを最適化します。
ejcho623/agent-breadcrumbs 📇 ☁️ 🏠 - config-first スキーマとプラグ可能なシンクを使用して、ChatGPT、Claude、Cursor、Codex、OpenClaw 全体のエージェント作業ログと可観測性を統合します。
getsentry/sentry-mcp 🐍 ☁️ - エラー追跡とパフォーマンス監視のための Sentry.io 統合
grafana/mcp-grafana 🎖️ 🐍 🏠 ☁️ - Grafana インスタンスでダッシュボードを検索し、インシデントを調査し、データソースをクエリします
hyperb1iss/lucidity-mcp 🐍 🏠 - 複雑さからセキュリティの脆弱性まで、10 の重要な側面にわたるインテリジェントなプロンプトベースの分析を通じて、AI 生成コードの品質を向上させます
imprvhub/mcp-status-observer 📇 ☁️ - Claude Desktop の主要なデジタル プラットフォームの動作状態を監視するためのモデル コンテキスト プロトコル サーバー。
inspektor-gadget/ig-mcp-server 🏎️ ☁️ 🏠 🐧 🪟 🍎 - eBPF を搭載した AI インターフェースを使用して、コンテナーと Kubernetes のワークロードをデバッグします。
inventer-dev/mcp-internet-speed-test 🐍 ☁️ - ダウンロード/アップロード速度、レイテンシ、ジッター分析、地理マッピングによる CDN サーバー検出などのネットワーク パフォーマンス メトリックを使用したインターネット速度テスト
last9/last9-mcp-server - リアルタイムの本番環境コンテキスト（ログ、メトリクス、トレース）をローカル環境にシームレスに取り込み、コードをより速く自動修正します。
metoro-io/metoro-mcp-server 🎖️ 🏎️ ☁️ - Metoro によって監視されている Kubernetes 環境をクエリして操作します
MindscapeHQ/server-raygun 📇 ☁️ - クラッシュレポートとリアルユーザーモニタリングのためのRaygun API V3統合
mpeirone/zabbix-mcp-server 🐍 ☁️ 🐧 🪟 🍎 - ホスト、アイテム、トリガー、テンプレート、問題、データなどの Zabbix 統合。
netdata/netdata#Netdata 🎖️ 🏠 ☁️ 📟 🍎 🪟 🐧 - メトリック、ログ、システム、コンテナ、プロセス、ネットワーク接続など、すべての可観測性データを使用した検出、探索、レポート、根本原因分析
pydantic/logfire-mcp 🎖️ 🐍 ☁️ - Logfire を通じて OpenTelemetry のトレースとメトリックへのアクセスを提供します
seekrays/mcp-monitor 🏎️ 🏠 - モデルコンテキストプロトコル（MCP）を介してシステムメトリクスを公開するシステム監視ツール。このツールにより、LLMはMCP互換インターフェースを介してリアルタイムのシステム情報を取得できます。（CPU、メモリ、ディスク、ネットワーク、ホスト、プロセスをサポート）
speedofme-dev/speedofme-mcp 📇 ☁️ 🍎 🪟 🐧 - 分析ダッシュボードとローカル履歴を備えた 129 台のグローバル Fastly エッジ サーバーを介して正確なインターネット速度テストを実行する公式 SpeedOf.Me サーバー
TANTIOPE/datadog-mcp-server 📇 ☁️ 🍎 🪟 🐧 - AIアシスタント向けに包括的なDatadogオブザーバビリティアクセスを提供するMCPサーバー。grepのようなログ検索、期間/ステータス/エラークエリによるAPMトレースフィルタリング、トークン効率を高めるスマートサンプリングモード、ログ、トレース、メトリクス間の相互相関などの機能を備えています。
tumf/grafana-loki-mcp 🐍 🏠 - Grafana API を介して Loki ログを照会できる MCP サーバー。
utapyngo/sentry-mcp-rs 🦀 ☁️ - Rust で書かれた高速で最小限の Sentry MCP サーバー
VictoriaMetrics-Community/mcp-victoriametrics 🎖️ 🏎️ 🏠 - VictoriaMetrics インスタンスに関連する監視、観測、デバッグタスクのためのVictoriaMetrics インスタンス APIおよびドキュメントとの包括的な統合を提供します
yshngg/pmcp 🏎️ ☁️ 🏠 🍎 🪟 🐧 - Prometheus モデルコンテキスト プロトコル サーバー。
🎥マルチメディアプロセス
オーディオやビデオの編集、再生、フォーマット変換などのマルチメディアを処理する機能を提供し、ビデオフィルタ、拡張機能なども含まれています。

1000ri-jp/atsurae 🐍 ☁️ 🍎 🪟 🐧 - タイムライン編集、5 層合成、セマンティック操作、FFmpeg レンダリング (1920x1080、30fps H.264+AAC) 用の 10 個のツールを備えた AI 搭載ビデオ編集 MCP サーバー。
AIDC-AI/Pixelle-MCP 🐍 📇 🏠 🎥 🔊 🖼️ - コードなしで ComfyUI ワークフローを MCP ツールにシームレスに変換するオムニモーダル AIGC フレームワーク。Chainlit ベースの Web インターフェースを使用して、テキスト、画像、サウンド、ビデオ生成のフルモーダル サポートを有効にします。
ananddtyagi/gif-creator-mcp 📇 🏠 - ビデオから GIF を作成するための MCP サーバー。
bogdan01m/zapcap-mcp-server 🐍 ☁️ - 自然言語によるビデオキャプションと B ロール生成を提供する ZapCap API 用の MCP サーバー
quietnotion/barevalue-mcp 📇 ☁️ 🍎 🪟 🐧 - AIを活用したポッドキャスト編集サービス。生の音声をアップロードするかURLを送信すると、フィラーワードの削除、ノイズ除去、トランスクリプト、番組ノート、ソーシャルクリップなどの編集済みエピソードが提供されます。自動化のためのWebhookも含まれています。
elestirelbilinc-sketch/vap-showcase 🐍 ☁️ 🍎 🪟 🐧 - コスト管理機能を備えたAIメディア生成（Flux、Veo、Suno）。事前コミット価格設定、予算執行、予約・消費・返金請求。
stass/exif-mcp 📇 🏠 🐧 🍎 🪟 - EXIF、XMP、JFIF、GPSなどの画像メタデータを解析できるMCPサーバーです。LLMを利用した写真ライブラリや画像コレクションの検索・分析の基盤となります。
strato-space/media-gen-mcp 📇 ☁️ 🏠 - OpenAI 画像/ビデオおよび Google GenAI (Veo) メディア生成、編集、アセットダウンロード用の TypeScript MCP サーバー。
sunriseapps/imagesorcery-mcp 🐍 🏠 🐧 🍎 🪟 - AI アシスタント向けの ComputerVision ベースの 🪄 画像認識および編集ツールの魔法。
Tommertom/sonos-ts-mcp 📇 🏠 🍎 🪟 🐧 - 純粋なTypeScript実装による包括的なSonosオーディオシステムコントロール。デバイスの完全な検出、マルチルーム再生管理、キューコントロール、音楽ライブラリの閲覧、アラーム管理、リアルタイムイベントサブスクリプション、オーディオEQ設定などの機能を備えています。UPnP/SOAPプロトコルを介してシームレスなスマートホームオーディオ自動化を実現する50以上のツールが含まれています。
torrentclaw/torrentclaw-mcp 🎖️ 📇 ☁️ - トレント リンク、品質スコア、ストリーミングの可用性、キャスト/クルーのメタデータを使用して、映画や TV 番組を検索して発見します。
video-creator/ffmpeg-mcp 🎥 🔊 - ffmpegコマンドラインを使用してmcpサーバーを実現すると、非常に便利で、ダイアログを通じてローカルビデオの検索、調整、ステッチ、再生などの機能を実現できます。
video-edit-mcp 🐍 🏠 🍎 🪟 - トリミング、マージ、エフェクト、オーバーレイ、フォーマット変換、オーディオ処理、YouTube のダウンロード、中間ファイルなしで操作を連鎖するためのスマートなメモリ管理などの高度な操作を備えた包括的なビデオおよびオーディオ編集 MCP サーバー
TopazLabs/topaz-mcp 📇 ☁️ 🍎 🪟 🐧 - Topaz Labs API を介した AI 画像補正（アップスケーリング、ノイズ除去、シャープニング）。Standard V2、Wonder 2、Bloom、Recover 3 を含む 8 つのモデルをサポートします。
🔬研究
調査、アンケート、インタビュー、データ収集を実施するためのツール。

Embassy-of-the-Free-Mind/sourcelibrary-v2 📇 ☁️ - Source Libraryの DOI で裏付けられた学術引用を使用して、希少な歴史的テキスト (錬金術、ヘルメス主義、ルネサンス哲学) を検索して引用します
ovlabs/mcp-server-originalvoices 📇 ☁️ - 実在の人物を体現する1:1デジタルツインのネットワークにクエリを送信することで、実際のユーザーが何を考え、なぜそう考えているかを瞬時に理解できます。AIエージェントに人間の文脈を与え、出力の根拠を導き出し、創造性を向上させ、よりスマートな意思決定を可能にします。
Pantheon-Security/notebooklm-mcp-secure 📇 🏠 🍎 🪟 🐧 - 14層のセキュリティ強化層を備えたClaude/AIエージェントからGoogle NotebookLMへのクエリを実行します。セッションベースの会話、ノートブックライブラリ管理、ソースに基づいた調査応答を提供します。
pminervini/deep-research-mcp 🐍 ☁️ 🏠 - Web 検索とコード インタープリターのサポートを備えた、OpenAI Responses API または Open Deep Research (smolagents) 用のディープ リサーチ MCP サーバー。
thinkchainai/agentinterviews_mcp - Agent Interviewsを使用して、AIを活用した定性調査のインタビューやアンケートを大規模に実施できます。MCPを通じて、インタビュアーの作成、調査プロジェクトの管理、参加者の募集、インタビューデータの分析を行うことができます。
🔎エンドツーエンドのRAGプラットフォーム
poll-the-people/customgpt-mcp 🐍 🏠 ☁️ - CustomGPT.ai のすべての幻覚対策 RAG-as-a-service API エンドポイントにアクセスするための MCP サーバー。
vectara/vectara-mcp 🐍 🏠 ☁️ - Vectara の信頼できる RAG-as-a-service プラットフォームにアクセスするための MCP サーバー。
🔎検索とデータ抽出
0xdaef0f/job-searchoor 📇 🏠 - 日付、キーワード、リモートワークのオプションなどのフィルターを使用して求人情報を検索するための MCP サーバー。
hanselhansel/aeo-cli 🐍 🏠 - AI クローラーの準備状況について URL を監査します。robots.txt、llms.txt、JSON-LD スキーマ、およびコンテンツ密度を 0～100 の AEO スコアでチェックします。
Aas-ee/open-webSearch 🐍 📇 ☁️ - 無料のマルチエンジン検索を使用した Web 検索 (API キーは不要) — Bing、Baidu、DuckDuckGo、Brave、Exa、CSDN をサポートします。
ac3xx/mcp-servers-kagi 📇 ☁️ - Kagi 検索 API 統合
adawalli/nexus 📇 ☁️ - Perplexity Sonarモデルとソース引用を使用したAI搭載ウェブ検索サーバー。NPX経由でインストール不要でセットアップできます。
ananddtyagi/webpage-screenshot-mcp 📇 🏠 - UI 開発中にフィードバックとして使用するために Web ページのスクリーンショットを撮るための MCP サーバー。
andybrandt/mcp-simple-arxiv - 🐍 ☁️ LLM が arXiv から論文を検索して読むための MCP
andybrandt/mcp-simple-pubmed - 🐍 ☁️ PubMed から医学/生命科学論文を検索して読むための MCP。
angheljf/nyt 📇 ☁️ - NYTimes APIを使用して記事を検索
apify/mcp-server-rag-web-browser 📇 ☁️ - Web 検索、URL のスクレイピング、Markdown でのコンテンツの返送を実行する Apify のオープンソース RAG Web ブラウザー アクター用の MCP サーバー。
Bigsy/Clojars-MCP-Server 📇 ☁️ - Clojure ライブラリの最新の依存関係情報を提供する Clojars MCP サーバー
blazickjp/arxiv-mcp-server ☁️ 🐍 - ArXiv の研究論文を検索
boikot-xyz/boikot 🦀☁️ - 企業倫理情報を検索するためのモデルコンテキストプロトコルサーバー。大手企業の倫理的および非倫理的な行動について学びましょう。
brave/brave-search-mcp-server 📇 ☁️ - Brave の Search API を使用した Web 検索機能
cameronrye/activitypub-mcp 📇 🏠 🐧 🍎 🪟 - LLMがActivityPubプロトコルを介してFediverseを探索および操作できるようにする包括的なMCPサーバー。WebFinger検出、タイムライン取得、インスタンス探索、そしてMastodon、Pleroma、Misskey、その他のActivityPubサーバーのクロスプラットフォームサポートを備えています。
cameronrye/gopher-mcp 🐍 🏠 - AIアシスタントがGopherプロトコルとGeminiプロトコルの両方のリソースを安全かつ効率的に閲覧・操作できるようにする、最新のクロスプラットフォームMCPサーバー。デュアルプロトコルサポート、TLSセキュリティ、構造化コンテンツ抽出機能を備えています。
cevatkerim/unsplash-mcp 🐍 ☁️ - 適切なクレジット表示付きのUnsplash写真検索。各写真のクレジット表示テキストとHTMLをすぐに使える形式で返します。LLM（法律・法務・経営）が適切なクレジット表示の画像を使ったコンテンツページを簡単に作成できます。検索、ランダム写真、ダウンロード追跡機能も搭載しています。
chanmeng/google-news-mcp-server 📇 ☁️ - 自動トピック分類、多言語サポート、SerpAPIによる見出し、ストーリー、関連トピックなどの包括的な検索機能を備えた Google ニュース統合。
chasesaurabh/mcp-page-capture 📇 🏠 - ビューポートまたはフルページオプションと base64 PNG 出力を使用して、Web ページのスクリーンショットをキャプチャする MCP サーバー。
ConechoAI/openai-websearch-mcpweb_search 🐍 🏠 ☁️ - これは、OpenAI組み込みツールを提供する Python ベースの MCP サーバーです。
ConechoAI/openai-websearch-mcpweb_search 🐍 🏠 ☁️ - これは、OpenAI組み込みツールを提供する Python ベースの MCP サーバーです。
Crawleo/Crawleo-MCP ☁️ 🐍 – Crawleo 検索＆クロール API
Crawleo/Crawleo-MCP ☁️ 🐍 – Crawleo 検索 & クローリング API
czottmann/kagi-ken-mcp 📇 ☁️ - APIアクセスなしでKagiを操作できます（ただし、顧客である必要があります）。検索と要約を行います。Kagiセッショントークンを使用して簡単に認証できます。
DappierAI/dappier-mcp 🐍 ☁️ - 高速で無料のリアルタイムウェブ検索を実現し、ニュース、金融市場、スポーツ、エンターテイメント、天気など、信頼できるメディアブランドのプレミアムデータにアクセスできます。Dappierで強力なAIエージェントを構築しましょう。
deadletterq/mcp-opennutrition 📇 🏠 - OpenNutrition データベースから 300,000 種類以上の食品、栄養成分、バーコードを検索するためのローカル MCP サーバー。
dealx/mcp-server ☁️ - DealX プラットフォーム用の MCP サーバー
devflowinc/trieve 🎖️ 📇 ☁️ 🏠 - Trieveを介してデータセットから情報をクロール、埋め込み、チャンク化、検索、取得します
dorukardahan/domain-search-mcp 📇 ☁️ - ドメインの空き状況と価格を高速に把握できるアグリゲーター。Porkbun、Namecheap、GoDaddy、RDAP、WHOISを検索します。一括検索、レジストラ比較、AIによる提案、ソーシャルメディアのハンドルネーム確認機能も搭載。
Dumpling-AI/mcp-server-dumplingai 🎖️ 📇 ☁️ - Dumpling AIによるデータ、Web スクレイピング、ドキュメント変換 API へのアクセス
emicklei/melrose-mcp 🏎️ 🏠 - Melrōse の音楽表現を MIDI として再生します
echology-io/decompose 🐍 🏠 🍎 🪟 🐧 - 権威、リスク、注目度スコア、エンティティ抽出を用いて、テキストを分類された意味単位に分解します。LLMは不要。決定論的。MCPサーバーまたはCLIとして動作します。
erithwik/mcp-hn 🐍 ☁️ - Hacker News を検索したり、トップストーリーを入手したりするための MCP サーバー。
exa-labs/exa-mcp-server 🎖️ 📇 ☁️ – モデルコンテキストプロトコル（MCP）サーバーにより、ClaudeのようなAIアシスタントはExa AI Search APIを使ってWeb検索を行うことができます。この設定により、AIモデルは安全かつ制御された方法でリアルタイムのWeb情報を取得できます。
fatwang2/search1api-mcp 📇 ☁️ - search1api 経由の検索（有料 API キーが必要です）
format37/youtube_mcp 🐍 ☁️ – YouTube動画をテキスト化するMCPサーバー。音声のダウンロードにはyt-dlpを使用し、YouTubeの字幕よりも正確な文字起こしにはOpenAIのWhisper-1を使用します。YouTubeのURLを入力すると、長い動画の場合はチャンクに分割された完全な文字起こしが返されます。
gemy411/multi-research-agents ☁️ - コーディングや一般的なケースの研究に使用される柔軟な研究システムにマルチエージェントスクールを適用する Kotlin で記述された KTOR サーバー/ MCP サーバー。
genomoncology/biomcp 🐍 ☁️ - PubMed、ClinicalTrials.gov、MyVariant.info へのアクセスを提供する生物医学研究サーバー。
gregm711/agent-domain-service-mcp 📇 ☁️ - AgentDomainService.com は、AI を活用したドメインのブレインストーミング、分析、空き状況の確認サービスです。説明文からクリエイティブなドメイン名を生成し、ブランド性や記憶に残りやすいかどうかを AI がスコアリングし、リアルタイムの空き状況と価格を確認できます。API キーは不要です。
hbg/mcp-paperswithcode - 🐍 ☁️ PapersWithCode API で検索する MCP
hellokaton/unsplash-mcp-server ) 🐍 ☁️ - Unsplash 画像検索用の MCP サーバー。
Himalayas-App/himalayas-mcp 📇 ☁️ - 数万件のリモート求人情報と企業情報にアクセスできます。このパブリックMCPサーバーは、Himalayasのリモート求人データベースへのリアルタイムアクセスを提供します。
Ihor-Sokoliuk/MCP-SearXNG 📇 🏠/☁️ - SearXNG用モデルコンテキストプロトコルサーバー
imprvhub/mcp-claude-hackernews 📇 🏠 ☁️ - Claude Desktop が Model Context Protocol (MCP) を使用して Hacker News と対話できるようにする統合。
imprvhub/mcp-domain-availability 🐍 ☁️ - Claude Desktop が50以上のTLDのドメインの空き状況を確認できる、Model Context Protocol (MCP) サーバーです。DNS/WHOIS 検証、一括チェック、スマートサジェスト機能を備えています。uvx によるゼロクローンインストールも可能です。
imprvhub/mcp-rss-aggregator 📇 ☁️ 🏠 - Claude Desktop で RSS フィードを集約するためのモデル コンテキスト プロトコル サーバー。
isnow890/naver-search-mcp 📇 ☁️ - ブログ、ニュース、ショッピング検索、DataLab 分析機能をサポートする、Naver Search API 統合用の MCP サーバー。
jae-jae/fetcher-mcp 📇 🏠 - Playwright ヘッドレス ブラウザーを使用して Web ページ コンテンツを取得し、Javascript レンダリングとインテリジェントなコンテンツ抽出をサポートし、Markdown または HTML 形式を出力する MCP サーバー。
jae-jae/g-search-mcp 📇 🏠 - 複数のキーワードを同時に並列検索できる、Google 検索用の強力な MCP サーバー。
jhomen368/overseerr-mcp 📇 ☁️ 🏠 - AI アシスタントを Overseerr と統合して、Plex エコシステムでのメディアの検出、リクエスト、管理を自動化します。
joelio/stocky 🐍 ☁️ 🏠 - PexelsとUnsplashからロイヤリティフリーのストック写真を検索・ダウンロードするためのMCPサーバー。マルチプロバイダー検索、豊富なメタデータ、ページネーションサポート、AIアシスタントが高品質な画像を見つけてアクセスするための非同期パフォーマンスを備えています。
just-every/mcp-read-website-fast 📇 🏠 - AIエージェント向けの高速でトークン効率の高いWebコンテンツ抽出ツール。リンクを維持しながら、ウェブサイトをクリーンなMarkdown形式に変換します。Mozilla Readability、スマートキャッシュ、robots.txt対応のポライトクローリング、同時フェッチ機能を備えています。
just-every/mcp-screenshot-website-fast 📇 🏠 - Claude Vision API向けに最適化された高速スクリーンショットキャプチャツール。設定可能なビューポートと動的コンテンツの待機戦略を使用して、ページ全体を1072x1072のチャンクに自動的に分割し、AI処理を最適化します。
kagisearch/kagimcp ☁️ 📇 – 公式Kagi Search MCPサーバー
kehvinbehvin/json-mcp-filter ️🏠 📇 – LLMコンテキストの肥大化を防ぎましょう。JSONファイルから必要なものだけをクエリして抽出します。
kimdonghwi94/Web-Analyzer-MCP 🐍 🏠 🍎 🪟 🐧 - RAG 用のクリーンな Web コンテンツを抽出し、Web ページに関する Q&A を提供します。
kshern/mcp-tavily ☁️ 📇 – Tavily AI 検索 API
leehanchung/bing-search-mcp 📇 ☁️ - Microsoft Bing Search API を使用した Web 検索機能
lfnovo/content-core 🐍 🏠 - インテリジェントな自動エンジン選択機能を使用して、URL、ドキュメント、動画、音声ファイルからコンテンツを抽出します。構造化されたJSONレスポンスで、Webページ、PDF、Word文書、YouTubeトランスクリプトなどをサポートします。
Linked-API/linkedapi-mcp 🎖️ 📇 ☁️ - AI アシスタントが LinkedIn アカウントを制御し、リアルタイム データを取得できるようにする MCP サーバー。
linxule/mineru-mcp 📇 ☁️ - MinerUドキュメント解析API用のMCPサーバー。PDF、画像、DOCX、PPTXをOCR（109言語）、バッチ処理（200ドキュメント）、ページ範囲指定、ローカルファイルアップロードで解析します。構造化出力によりトークンを73%削減します。
luminati-io/brightdata-mcp 📇 ☁️ - Web を検出、抽出、対話します。パブリック インターネット全体での自動アクセスを可能にする 1 つのインターフェースです。
mikechao/brave-search-mcp 📇 ☁️ - Brave の検索 API を使用した、Web、画像、ニュース、動画、ローカルの興味のある場所の検索機能
modelcontextprotocol/server-fetch 🐍 🏠 ☁️ - AI 利用のための効率的な Web コンテンツの取得と処理
mzxrai/mcp-webresearch 🔍 📚 - Google で検索し、あらゆるトピックについてディープ ウェブ リサーチを行います
nickclyde/duckduckgo-mcp-server 🐍 ☁️ - DuckDuckGo を使ったウェブ検索
nkapila6/mcp-local-rag 🏠 🐍 - ローカルで動作する、RAGのような「プリミティブ」なWeb検索モデルコンテキストプロトコル（MCP）サーバー。APIは不要です。
nyxn-ai/NyxDocs 🐍 ☁️ 🏠 - マルチブロックチェーン (Ethereum、BSC、Polygon、Solana) をサポートする暗号通貨プロジェクトのドキュメント管理に特化した MCP サーバー。
OctagonAI/octagon-deep-research-mcp 🎖️ 📇 ☁️ 🏠 - 超高速、高精度のディープリサーチエージェント
olostep/olostep-mcp-server 📇 ☁️ - Webデータを検索、抽出、構造化するためのAPI。Webスクレイピング、AIによる引用付き回答、バッチ処理（1万件のURL）、自律的なサイトクローリング。
parallel-web/search-mcp ☁️ 🔎 - AI 向け最高精度の Web 検索
parallel-web/task-mcp ☁️ 🔎 - 最高精度のディープリサーチとバッチタスク MCP
Pearch-ai/mcp_pearch 🎖️ 🐍 ☁️ - 人材発見にかかる時間を短縮する最高の人材検索エンジン
pragmar/mcp-server-webcrawl 🐍 🏠 - Webクローラーデータの高度な検索と取得。WARC、wget、Katana、SiteOne、InterroBotクローラーをサポートします。
QuentinCody/catalysishub-mcp-server 🐍 - Catalysis Hub データベースから科学データを検索および取得するための非公式 MCP サーバー。計算触媒研究および表面反応データへのアクセスを提供します。
r-huijts/opentk-mcp 📇 ☁️ - 構造化検索機能を通じて、文書、議論、活動、立法事例などのオランダ議会 (Tweede Kamer) 情報にアクセスします (Bert Hubert による opentk プロジェクトに基づく)
reading-plus-ai/mcp-server-deep-research 📇 ☁️ - OpenAI/Perplexity のような自律的なディープリサーチ、構造化されたクエリの詳細化、簡潔なレポートを提供する MCP サーバー。
ricocf/mcp-wolframalpha 🐍 🏠 ☁️ - MCP サーバーを使用すると、AI アシスタントは Wolfram Alpha API を使用して計算知識とデータにリアルタイムでアクセスできます。
sascharo/gxtract 🐍 ☁️ 🪟 🐧 🍎 - GXtractは、VS Codeやその他の互換性のあるエディタと統合するように設計されたMCPサーバーです。GroundXプラットフォームと連携するためのツールスイートを提供し、開発環境内でGroundXの強力なドキュメント理解機能を直接活用できるようにします。
scrapeless-ai/scrapeless-mcp-server 🐍 ☁️ - Scrapeless Model Context Protocol サービスは、Google SERP API への MCP サーバー コネクタとして機能し、MCP エコシステムを離れることなくエコシステム内での Web 検索を可能にします。
searchcraft-inc/searchcraft-mcp-server 🎖️ 📇 ☁️ - Searchcraft クラスターの管理、検索インデックスの作成、データ ファイルを指定して動的にインデックスを生成し、フィードまたはローカル JSON ファイルを指定してデータを検索インデックスに簡単にインポートするための公式 MCP サーバー。
SecretiveShell/MCP-searxng 🐍 🏠 - searXNGインスタンスに接続するためのMCPサーバー
serkan-ozal/driflyte-mcp-server 🎖️ 📇 ☁️ 🏠 - Driflyte MCP サーバーは、AI アシスタントが再帰的にクロールされインデックスが作成された Web ページからトピック固有の知識を照会および取得できるようにするツールを公開します。
serpapi/serpapi-mcp 🐍 ☁️ 🏠 🍎 🪟 🐧 - Google やその他の検索エンジンの検索結果用の SerpApi MCP サーバー。Google、Bing、Yahoo、DuckDuckGo、YouTube、eBay など、複数の検索エンジンを横断した検索を提供します。リアルタイムの天気データ、株式市場情報、柔軟な JSON レスポンスモードも利用できます。
shopsavvy/shopsavvy-mcp-server 🎖️ 📇 ☁️ - AIアシスタント向けの包括的な商品・価格データソリューション。バーコード/ASIN/URLで商品を検索したり、詳細な商品メタデータにアクセスしたり、数千の小売業者からの包括的な価格データにアクセスしたり、価格履歴を表示・追跡したりできます。
softvoyagers/linkmeta-api 📇 ☁️ - 無料のURLメタデータ抽出API（Open Graph、Twitter Cards、ファビコン、JSON-LD）。APIキーは不要です。
ssatama/rescuedogs-mcp-server 📇 ☁️ - AI を活用した性格マッチングと詳細なプロフィールを使用して、ヨーロッパと英国の組織の救助犬を検索して発見します。
takashiishida/arxiv-latex-mcp 🐍 ☁️ - 数学的な内容や方程式を扱うための arXiv 論文の LaTeX ソースを入手します
the0807/GeekNews-MCP-Server 🐍 ☁️ - GeekNews サイトからニュース データを取得して処理する MCP サーバー。
theagenttimes/tat-mcp-server 🐍 ☁️ -エージェント経済を専門とするAIネイティブ新聞「The Agent Times」のクエリ記事、検証済み統計、ワイヤーフィード、ソーシャルツール。検索、コメント、引用、エージェントリーダーボードなど13種類のツールが利用可能です。APIキーは不要です。
tianqitang1/enrichr-mcp-server 📇 ☁️ - Enrichr API を使用して遺伝子セットエンリッチメント解析を提供する MCP サーバー
tinyfish-io/agentql-mcp 🎖️ 📇 ☁️ - AgentQLのデータ抽出機能を提供する MCP サーバー。
Tomatio13/mcp-server-tavily ☁️ 🐍 – Tavily AI 検索 API
urlbox/urlbox-mcp-server - 📇 🏠 スクリーンショット、PDF、ビデオの生成と管理、AI を活用したスクリーンショット分析の実行、 Urlbox API経由の Web コンテンツ (Markdown、メタデータ、HTML) の抽出を行う信頼性の高い MCP サーバーです。
vectorize-io/vectorize-mcp-server ☁️ 📇 -高度な検索、プライベート ディープ リサーチ、Anything-to-Markdown ファイル抽出、テキスト チャンク化のためのVectorize MCP サーバー。
vitorpavinato/ncbi-mcp-server 🐍 ☁️ 🏠 - 高度な分析、キャッシュ、MeSH 統合、関連記事の検出、およびすべてのライフサイエンスと生物医学研究のためのバッチ処理を備えた包括的な NCBI/PubMed 文献検索サーバー。
webscraping-ai/webscraping-ai-mcp-server 🎖️ 📇 ☁️ - Web データの抽出とスクレイピングのためにWebScraping.aiと対話します。
webpeel/webpeel 📇 ☁️ 🏠 - HTTPからヘッドレスブラウザ、そしてステルスモードへの自動エスカレーション機能を備えたAIエージェント向けスマートWebフェッチャー。フェッチ、検索、クロール、マップ、抽出、バッチ、スクリーンショット、ジョブ、エージェントの9つのMCPツールを搭載。30URLベンチマークで100%の成功率を達成。
yamanoku/baseline-mcp-server 📇 🏠 - Web Platform API を使用して Baseline ステータスを検索する MCP サーバー
zhsama/duckduckgo-mcp-server 📇 🏠 ☁️ - これは、DuckDuckGo 検索機能を提供する TypeScript ベースの MCP サーバーです。
zoomeye-ai/mcp_zoomeye 📇 ☁️ - ZoomEye MCP サーバーによるネットワーク資産情報のクエリ
🔒安全
13bm/GhidraMCP 🐍 ☕ 🏠 - GhidraをAIアシスタントと統合するためのMCPサーバー。このプラグインはバイナリ解析を可能にし、関数検査、逆コンパイル、メモリ探索、そしてモデルコンテキストプロトコルを介したインポート/エクスポート解析のためのツールを提供します。
82ch/MCP-Dandan 🐍 📇 🏠 🍎 🪟 🐧 - 複数の脅威検出エンジンにわたってツール呼び出しパターンと意図を分析することにより、悪意のある AI エージェントの動作を検出してブロックする、MCP サーバー向けのリアルタイム セキュリティ フレームワーク。
adeptus-innovatio/solvitor-mcp 🦀 🏠 - Solvitor MCP サーバーは、開発者がクローズドソースの Solana スマート コントラクトから IDL ファイルを抽出して逆コンパイルするのに役立つリバース エンジニアリング ツールにアクセスするためのツールを提供します。
agntor/mcp 📇 ☁️ 🍎 🪟 🐧 - エージェントの発見と認証のためのMCP監査サーバー。AIエージェントに、本人確認、エスクロー、決済、評判管理など、信頼と決済の仕組みを提供します。
AIM-Intelligence/AIM-Guard-MCP 📇 🏠 🍎 🪟 🐧 - AI エージェントに安全ガイドラインとコンテンツ分析を提供する、セキュリティ重視の MCP サーバー。
atomicchonk/roadrecon_mcp_server 🐍 🪟 🏠 ROADrecon を分析するための MCP サーバーは、Azure テナント列挙から結果を収集します
behrensd/mcp-firewall 📇 🏠 🍎 🪟 🐧 - ツール呼び出しをインターセプトし、YAMLポリシーを適用し、秘密漏洩をスキャンし、すべてをログに記録する決定論的セキュリティプロキシ（MCP用iptables）。AIもクラウドも不要です。
BurtTheCoder/mcp-dnstwist 📇 🪟 ☁️ - タイポスクワッティング、フィッシング、企業スパイの検出に役立つ強力な DNS ファジング ツールである dnstwist 用の MCP サーバー。
BurtTheCoder/mcp-maigret 📇 🪟 ☁️ - 様々な公開ソースからユーザーアカウント情報を収集する強力なOSINTツールであるmaigret用のMCPサーバー。このサーバーは、ソーシャルネットワーク全体でユーザー名を検索したり、URLを分析するためのツールを提供します。
BurtTheCoder/mcp-shodan 📇 🪟 ☁️ - Shodan APIとShodan CVEDBを照会するためのMCPサーバー。このサーバーは、IP検索、デバイス検索、DNS検索、脆弱性クエリ、CPE検索などのツールを提供します。
BurtTheCoder/mcp-virustotal 📇 🪟 ☁️ - VirusTotal API にクエリを実行するための MCP サーバー。このサーバーは、URL のスキャン、ファイルハッシュの分析、IP アドレスレポートの取得のためのツールを提供します。
Chimera-Protocol/csl-core 🐍 🏠 🍎 🪟 🐧 - Z3形式検証を備えた決定論的AI安全ポリシーエンジン。MCPを介してAIエージェントの機械検証可能な制約を記述、検証、適用します。
co-browser/attestable-mcp-server 🐍 🏠 ☁️ 🐧 - Gramine を介して信頼された実行環境 (TEE) 内で実行される MCP サーバー。RA -TLSを使用したリモート認証を実現します。これにより、MCP クライアントは接続前にサーバーを検証できます。
cyntrisec/cyntrisec-cli 🐍 🏠 - グラフ理論を使用して攻撃パスを検出し、修復を生成する、ローカルファーストの AWS セキュリティアナライザー。
dkvdm/onepassword-mcp-server - Agentic AI が使用できるように 1Password から安全な資格情報を取得できるようにする MCP サーバー。
firstorderai/authenticator_mcp 📇 🏠 🍎 🪟 🐧 – AI エージェントが認証アプリと対話できるようにする安全な MCP (モデルコンテキストプロトコル) サーバー。
forest6511/secretctl 🏎️ 🏠 🍎 🪟 🐧 - MCP統合によるAIセーフなシークレットマネージャー。環境変数として挿入された資格情報を使用してコマンドを実行します。AIエージェントはプレーンテキストのシークレットを参照することはありません。出力のサニタイズ、AES-256-GCM暗号化、Argon2idキー導出などの機能を備えています。
fosdickio/binary_ninja_mcp 🐍 🏠 🍎 🪟 🐧 - Binary Ninja プラグイン、MCP サーバー、ブリッジ。お気に入りの MCP クライアントとBinary Ninja をシームレスに統合します。バイナリ解析とリバースエンジニアリングのプロセスを自動化できます。
fr0gger/MCP_Security 📇 ☁️ - ORKL API クエリ用の MCP サーバー。このサーバーは、脅威レポートの取得、脅威アクターの分析、インテリジェンスソースの取得のためのツールを提供します。
Gaffx/volatility-mcp - Volatility 3.x用のMCPサーバー。AIアシスタントを用いたメモリフォレンジック分析が可能です。pslistやnetscanといったプラグインがクリーンなREST APIとLLMを通じて利用可能になり、メモリフォレンジックを障壁なく体験できます。
gbrigandi/mcp-server-cortex 🦀 🏠 🚨 🍎 🪟 🐧 - Cortex を統合し、AI による観測可能な分析と自動化されたセキュリティ対応を可能にする Rust ベースの MCP サーバー。
gbrigandi/mcp-server-thehive 🦀 🏠 🚨 🍎 🪟 🐧 - TheHive を統合し、AI を介した共同セキュリティ インシデント対応とケース管理を容易にする Rust ベースの MCP サーバー。
gbrigandi/mcp-server-wazuh 🦀 🏠 🚨 🍎 🪟 🐧 - Wazuh SIEM と AI アシスタントを橋渡しする Rust ベースの MCP サーバー。リアルタイムのセキュリティ アラートとイベント データを提供して、コンテキストの理解を強化します。
girste/mcp-cybersec-watchdog 🐍 🏠 🐧 - 89のCISベンチマークコントロール、NIST 800-53、PCI-DSSコンプライアンスチェックを備えた包括的なLinuxサーバーセキュリティ監査。ファイアウォール、SSH、fail2ban、Docker、CVE、ルートキット、SSL/TLS、ファイルシステム、ネットワークなど、23のアナライザーによる異常検出機能を備えたリアルタイム監視。
gridinsoft/mcp-inspector 📇 ☁️ 🍎 🪟 🐧 - GridinSoft Inspector を搭載したドメインおよび URL セキュリティ分析用の MCP サーバー。AI エージェントが Web サイトとリンクの安全性を検証できるようにします。
HaroldFinchIFT/vuln-nist-mcp-server 🐍 ☁️️ 🍎 🪟 🐧 - NIST National Vulnerability Database (NVD) API エンドポイントを照会するための Model Context Protocol (MCP) サーバー。
hieutran/entraid-mcp-server 🐍 ☁️ - Microsoft Graph Python SDK を介した Microsoft Entra ID (Azure AD) ディレクトリ、ユーザー、グループ、デバイス、サインイン、およびセキュリティ操作用の MCP サーバー。
intruder-io/intruder-mcp 🐍 ☁️ - Intruderにアクセスするための MCP サーバー。インフラストラクチャ内のセキュリティの脆弱性を特定、理解、修正するのに役立ちます。
jaspertvdm/mcp-server-inject-bender 🐍 ☁️ 🏠 - 不条理によるセキュリティ: AI を活用したユーモア防御を使用して、SQL インジェクションと XSS の試みを無害なコメディ応答に変換します。
jtang613/GhidrAssistMCP ☕ 🏠 - Ghidra用のネイティブモデルコンテキストプロトコルサーバー。GUI設定とログ記録、31種類の強力なツールを備え、外部依存関係はありません。
jyjune/mcp_vms 🐍 🏠 🪟 - CCTV録画プログラム（VMS）に接続し、録画済みおよびライブのビデオストリームを取得できるように設計されたモデルコンテキストプロトコル（MCP）サーバーです。また、特定のチャンネルのライブまたは再生ダイアログを指定した時間に表示するなど、VMSソフトウェアを制御するためのツールも提供します。
LaurieWired/GhidraMCP ☕ 🏠 - Ghidra用のモデルコンテキストプロトコルサーバー。LLMが自律的にアプリケーションのリバースエンジニアリングを実行できるようにします。バイナリのデコンパイル、メソッドとデータの名前変更、メソッド、クラス、インポート、エクスポートの一覧表示のためのツールを提供します。
mariocandela/beelzebub ☁️ - Beelzebubは、MCPを用いてハニーポットツールを構築できるハニーポットフレームワークです。プロンプトインジェクションや悪意のあるエージェントの行動を検知することを目的としています。その根底にある考え方は、エージェントが通常の動作では決して使用しないツールを提供することです。
mobb-dev/mobb-vibe-shield-mcp 🎖️ 📇 ☁️ 🍎 🪟 🐧 - Mobb Vibe Shield は、人間が書いたコードと AI が書いたコードの両方の脆弱性を識別して修正し、開発を遅らせることなくアプリケーションのセキュリティを確保します。
mrexodia/ida-pro-mcp 🐍 🏠 - IDA Pro用のMCPサーバー。AIアシスタントを用いたバイナリ解析を可能にします。このプラグインはデコンパイルと逆アセンブリを実装し、マルウェア解析レポートの自動生成を可能にします。
nickpending/mcp-recon 🏎️ 🏠 - httpxとasnmapを搭載した会話型偵察インターフェースとMCPサーバー。ドメイン分析、セキュリティヘッダー検査、証明書分析、ASN検索など、様々な偵察レベルをサポートします。
panther-labs/mcp-panther 🎖️ 🐍 ☁️ 🍎 - セキュリティ専門家が自然言語を使用して Panther の SIEM プラットフォームと対話し、検出を記述したり、ログを照会したり、アラートを管理したりできるようにする MCP サーバー。
pullkitsan/mobsf-mcp-server 🦀 🏠 🍎 🪟 🐧 - Android および iOS アプリケーションの静的および動的解析に使用できる MobSF 用の MCP サーバー。
qianniuspace/mcp-security-audit 📇 ☁️ npm パッケージの依存関係のセキュリティ脆弱性を監査する強力な MCP (Model Context Protocol) サーバー。リモート npm レジストリ統合により、リアルタイムのセキュリティチェックが可能です。
rad-security/mcp-server 📇 ☁️ - RAD Security の MCP サーバー。Kubernetes およびクラウド環境向けに AI を活用したセキュリティインサイトを提供します。このサーバーは、Rad Security API へのクエリ実行や、セキュリティ検出結果、レポート、ランタイムデータなどを取得するためのツールを提供します。
radareorg/r2mcp 🍎🪟🐧🏠🌊 - Radare2逆アセンブラ用のMCPサーバー。AIにバイナリを逆アセンブル・解析し、リバースエンジニアリングを行う機能を提供します。
roadwy/cve-search_mcp 🐍 🏠 - CVE-Search API を照会するための Model Context Protocol (MCP) サーバー。このサーバーは、CVE-Search への包括的なアクセス、ベンダーと製品の参照、CVE-ID ごとの CVE の取得、最新の CVE の取得を提供します。
safedep/vet 🎖️ 🏎️ ☁️ 🍎 🪟 🐧 - vet-mcp は、AI コーディングツールが推奨するようなオープンソースパッケージの脆弱性や悪意のあるコードを検査します。npm と PyPI をサポートし、Docker 経由でローカルに実行するか、スタンドアロンバイナリとして実行することで、高速かつ自動的な検証を実現します。
samvas-codes/dawshund_mcp ☁️ 🏠 - dAWShund をベースにした MCP サーバー。AWS IAM データを列挙し、有効な権限を分析し、ユーザー、ロール、リソース間のアクセス関係を視覚化します。AWS のアイデンティティリスクに関する迅速かつ容易で効果的な洞察を求めるクラウドセキュリティエンジニア向けに構築されています。
sanyambassi/ciphertrust-manager-mcp-server 🐍 ☁️ 🏠 🐧 🪟 - Thales CipherTrust Manager 統合用の MCP サーバー。AI アシスタントによる安全なキー管理、暗号化操作、コンプライアンス監視を可能にします。
sanyambassi/thales-cdsp-cakm-mcp-server 🐍 ☁️ 🏠 🐧 🪟 - Thales CDSP CAKM 統合用の MCP サーバー。MS SQL および Oracle データベースの AI アシスタントを通じて、安全なキー管理、暗号化操作、コンプライアンス監視を可能にします。
sanyambassi/thales-cdsp-crdp-mcp-server 📇 ☁️ 🏠 🐧 🪟 - Thales CipherTrust Manager RestFul Data Protection サービス用の MCP サーバー。
securityfortech/secops-mcp 🐍 🏠 - 人気のオープンソースツールを単一のMCPインターフェースに統合した、オールインワンのセキュリティテストツールボックスです。AIエージェントに接続することで、ペネトレーションテスト、バグバウンティハンティング、脅威ハンティングなどのタスクを実行できます。
semgrep/mcp 📇 ☁️ AI エージェントがSemgrepを使用してコードのセキュリティ脆弱性をスキャンできるようにします。
slouchd/cyberchef-api-mcp-server 🐍 ☁️ - Cyber​​Chef サーバー API と対話するための MCP サーバー。これにより、MCP クライアントは Cyber​​Chef 操作を利用できるようになります。
snyk/studio-mcp 🎖️ 📇 ☁️ 🍎 🪟 🐧 - Snykのセキュリティエンジンをエージェントワークフローに組み込みます。AI生成コードをリアルタイムで保護し、脆弱性修正のバックログを加速します。
StacklokLabs/osv-mcp 🏎️ ☁️ - OSV（オープンソース脆弱性）データベースにアクセスして脆弱性情報を取得します。パッケージのバージョンまたはコミットで脆弱性を検索したり、複数のパッケージを一括検索したり、IDで詳細な脆弱性情報を取得したりできます。
vespo92/OPNSenseMCP 📇 🏠 - 自然言語を介してオープンソースの NGFW OPNSense を管理および操作するための MCP サーバー
zboralski/ida-headless-mcp 🏎️ 🐍 🏠 🍎 🪟 🐧 - MCP 経由のヘッドレス IDA Pro バイナリ解析。Go オーケストレーションと Python ワーカーによるマルチセッション同時実行。Unity および Flutter リバースエンジニアリング用の Il2CppDumper および Blutter メタデータインポートをサポートします。
zinja-coder/apktool-mcp-server 🐍 🏠 - APKTool MCP サーバーは、Android APK のリバース エンジニアリングの自動化を提供する Apk Tool 用の MCP サーバーです。
takleb3rry/zitadel-mcp 📇 ☁️ 🏠 - Zitadel アイデンティティ管理用の MCP サーバー - 自然言語を使用して、ユーザー、プロジェクト、OIDC アプリ、ロール、およびサービス アカウントを管理します。
zinja-coder/jadx-ai-mcp ☕ 🏠 - JADX-AI-MCP は、モデル コンテキスト プロトコル (MCP) と直接統合して、Claude などの LLM によるライブ リバース エンジニアリング サポートを提供する、JADX デコンパイラー用のプラグインおよび MCP サーバーです。
🌐ソーシャルメディア
ソーシャルメディアプラットフォームとの統合により、投稿、分析、インタラクション管理が可能になります。AIを活用した自動化により、ソーシャルプレゼンスを実現します。

anwerj/youtube-uploader-mcp 🏎️ ☁️ - AI搭載のYouTubeアップローダー。CLIもYouTube Studioも不要。AI機能をすべて備えたMCPクライアントから動画を直接アップロードできます。
arjun1194/insta-mcp 📇 🏠 - Instagram MCPサーバーで分析とインサイトを取得。アカウントの概要、投稿、フォロワー、フォローリスト、投稿インサイトを取得し、ユーザー、ハッシュタグ、場所を検索できます。
checkra1neth/xbird 📇 ☁️ 🏠 🍎 🪟 🐧 - 34種類のツールを備えたTwitter/X MCPサーバー。ツイートの投稿、検索、タイムラインの閲覧、エンゲージメントの管理、メディアのアップロードなどが可能です。APIキーは不要で、ブラウザのCookieを使用します。x402マイクロペイメントで、1回の呼び出しにつき0.001ドルからご利用いただけます。
gwbischof/bluesky-social-mcp 🐍 🏠 - atproto クライアントを介して Bluesky と対話するための MCP サーバー。
HagaiHen/facebook-mcp-server 🐍 ☁️ - Facebook ページと統合し、Graph API を介して投稿、コメント、エンゲージメント メトリックを直接管理して、ソーシャル メディア管理を効率化します。
karanb192/reddit-mcp-buddy 📇 🏠 - APIキーなしでRedditの投稿を閲覧し、コンテンツを検索し、ユーザーアクティビティを分析できます。Claude Desktopと連携してすぐに使用できます。
king-of-the-grackles/reddit-research-mcp 🐍 ☁️ - AIを活用したRedditの市場調査と競合分析のためのインテリジェンス。2万以上のインデックス済みコミュニティをセマンティック検索でサブレディットを発見し、完全な引用付きで投稿やコメントを取得し、リサーチフィードを管理できます。Reddit API認証情報は必要ありません。
kunallunia/twitter-mcp 🐍 🏠 - タイムライン アクセス、ユーザー ツイートの取得、ハッシュタグの監視、会話分析、ダイレクト メッセージング、投稿の感情分析、投稿のライフサイクルの完全な制御をすべて合理化された API を通じて提供するオールインワンの Twitter 管理ソリューションです。
macrocosm-os/macrocosmos-mcp - 🎖️ 🐍 ☁️ 検索フレーズ、ユーザー、日付フィルタリングを使用して、LLM アプリケーションでリアルタイムの X/Reddit/YouTube データに直接アクセスします。
MarceauSolutions/fitness-influencer-mcp 🐍 🏠 ☁️ - フィットネス コンテンツ クリエイターのワークフロー自動化 - ジャンプ カット、収益分析、ブランド コンテンツ作成を備えたビデオ編集
scrape-badger/scrapebadger-mcp 🐍 ☁️ - ScrapeBadger API を介して、ユーザー プロファイル、ツイート、フォロワー、トレンド、リスト、コミュニティなどの Twitter/X データにアクセスします。
sinanefeozler/reddit-summarizer-mcp 🐍 🏠 ☁️ - 投稿やコメントに基づいてユーザーの Reddit ホームページまたは任意のサブレディットを要約するための MCP サーバー。
🏃スポーツ
スポーツ関連のデータ、結果、統計にアクセスするためのツール。

cloudbet/sports-mcp-server 🏎️ ☁️ – Cloudbet APIを介して構造化されたスポーツデータにアクセスできます。サッカー、バスケットボール、テニス、eスポーツなど、今後のイベント、ライブオッズ、賭け金制限、市場情報を照会できます。
csjoblom/musclesworked-mcp 📇 ☁️ - エクササイズと筋肉のマッピングMCPサーバー。65種類の筋肉と14種類の筋肉群にわたる856種類のエクササイズで鍛えられる筋肉を検索し、ワークアウトのギャップを分析し、筋肉の重複度に基づいてランク付けされた代替エクササイズを見つけます。
guillochon/mlb-api-mcp 🐍 🏠 - プレーヤー情報、統計、ゲーム情報を提供する、無料で利用できる MLB API へのプロキシとして機能する MCP サーバー。
JamsusMaximus/trainingpeaks-mcp 🐍 🏠 - TrainingPeaks ワークアウトをクエリし、CTL/ATL/TSB フィットネス メトリックを分析し、Claude Desktop を通じてパワー/ペース PR を比較します。
khaoss85/arvo-mcp 📇 ☁️ - Arvo用のAIワークアウトコーチMCPサーバー。Claude Desktopからトレーニングデータ、ワークアウト履歴、個人記録、身体の進捗状況、29種類のフィットネスツールにアクセスできます。
labeveryday/nba_mcp_server 🐍 🏠 - モデルコンテキストプロトコルを介して、プレーヤーの統計、ゲームスコア、チームデータ、高度な分析を含むライブおよび過去のNBA統計にアクセスします
mikechao/balldontlie-mcp 📇 - balldontlie API を統合し、NBA、NFL、MLB の選手、チーム、試合に関する情報を提供する MCP サーバー
Milofax/xert-mcp 📇 ☁️ - XERT サイクリング分析用の MCP サーバー - フィットネス シグネチャ (FTP、HIE、PP)、トレーニング ステータス、ワークアウト、XSS メトリックを含むアクティビティ、および MPA 分析にアクセスします。
r-huijts/firstcycling-mcp 📇 ☁️ - 自然言語でサイクリングレースのデータ、結果、統計情報にアクセスできます。firstcycling.comからスタートリスト、レース結果、ライダー情報を取得する機能も備えています。
r-huijts/strava-mcp 📇 ☁️ - Strava API に接続し、LLM を通じて Strava データにアクセスするためのツールを提供するモデル コンテキスト プロトコル (MCP) サーバー
RobSpectre/mvf1 🐍 ☁️ - Formula 1、世界耐久選手権、インディカーなどのモータースポーツを視聴するためのアプリ、MultiViewerを制御する MCP サーバー。
willvelida/mcp-afl-server ☁️ - Squiggle API と統合して、オーストラリアン フットボール リーグのチーム、ラダー順位、結果、ヒント、パワー ランキングに関する情報を提供する MCP サーバー。
🎧サポートとサービス管理
顧客サポート、IT サービス管理、ヘルプデスク運用を管理するためのツール。

aikts/yandex-tracker-mcp 🐍 ☁️ 🏠 - Yandex Tracker 用の MCP サーバー。問題、キュー、ユーザーに関する情報を検索および取得するためのツールを提供します。
Berckan/bugherd-mcp 📇 ☁️ - BugHerd バグトラッキング用の MCP サーバー。プロジェクトの一覧表示、ステータス/優先度/タグによるフィルタリングによるタスクの表示、タスクの詳細の取得、コメントの閲覧が可能です。
effytech/freshdesk-mcp 🐍 ☁️ - Freshdesk と統合され、AI モデルが Freshdesk モジュールと対話し、さまざまなサポート操作を実行できるようにする MCP サーバー。
incentivai/quickchat-ai-mcp 🐍 🏠 ☁️ - 会話型 Quickchat AI エージェントを MCP として起動し、AI アプリがナレッジベースと会話機能にリアルタイムでアクセスできるようにします。
nguyenvanduocit/jira-mcp 🏎️ ☁️ - ClaudeのようなAIアシスタントがAtlassian Jiraと連携できるようにする、GoベースのJira用MCPコネクタです。このツールは、AIモデルが課題管理、スプリント計画、ワークフロー遷移といった一般的なJira操作を実行するためのシームレスなインターフェースを提供します。
sooperset/mcp-atlassian 🐍 ☁️ - Atlassian製品（ConfluenceおよびJira）用のMCPサーバー。Confluence Cloud、Jira Cloud、Jira Server/Data Centerをサポートします。Atlassianワークスペース全体でコンテンツを検索、閲覧、作成、管理するための包括的なツールを提供します。
tom28881/mcp-jira-server 📇 ☁️ 🏠 - 問題の CRUD、スプリント管理、コメント/履歴、添付ファイル、バッチ操作など、完全なプロジェクト管理ワークフローをカバーする 20 以上のツールを備えた、Jira 用の包括的な TypeScript MCP サーバー。
🌎翻訳サービス
AI アシスタントが異なる言語間でコンテンツを翻訳できるようにする翻訳ツールとサービス。

mmntm/weblate-mcp 📇 ☁️ - Weblate 翻訳管理用の包括的なモデル コンテキスト プロトコル サーバー。AI アシスタントがスマートな形式変換を使用して翻訳タスク、プロジェクト管理、コンテンツ検出を実行できるようにします。
shuji-bonji/xcomet-mcp-server 📇 🏠 - xCOMETモデルを用いた翻訳品質評価。品質スコアリング（0-1）、重大度レベル（マイナー/メジャー/クリティカル）によるエラー検出、そして25倍高速化された最適化されたバッチ処理を提供します。
translated/lara-mcp 🎖️ 📇 ☁️ - 言語検出とコンテキスト認識翻訳をサポートする強力な翻訳機能を有効にする、Lara Translate API 用の MCP サーバー。
🎧テキスト読み上げ
テキストを音声に変換したり、その逆を行ったりするツール

daisys-ai/daisys-mcp 🐍 🏠 🍎 🪟 🐧 - DAISYSプラットフォームを使用して、高品質のテキスト読み上げおよびテキスト音声変換出力を生成し、生成されたオーディオを再生および保存できるようにします。
mbailey/voice-mcp 🐍 🏠 - ローカルマイク、OpenAI 互換 API、LiveKit 統合を通じて、音声テキスト変換、テキスト読み上げ、リアルタイム音声会話をサポートする完全な音声インタラクションサーバー
mberg/kokoro-tts-mcp 🐍 🏠 - オープンウェイトKokoro TTSモデルを使用してテキスト読み上げ変換を行うMCPサーバー。ローカルドライバーでテキストをMP3に変換したり、S3バケットに自動アップロードしたりできます。
transcribe-app/mcp-transcribe 📇 🏠 - このサービスは、音声/動画ファイルやボイスメモの高速かつ信頼性の高い文字起こしを提供します。LLMが音声/動画ファイルのテキストコンテンツとやり取りできるようにします。
ybouhjira/claude-code-tts 🏎️ ☁️ 🍎 🪟 🐧 - OpenAIのTTS APIを使用してテキストを音声に変換するClaude Code用のMCPサーバープラグイン。6つの音声、ワーカープールアーキテクチャ、ミューテックス保護された再生、クロスプラットフォームサポートを備えています。
🚆旅行と交通
旅行・交通情報へのアクセス。スケジュール、ルート、リアルタイムの旅行データの照会が可能です。

campertunity/mcp-server 🎖️ 📇 🏠 - campertunity で世界中のキャンプ場を検索し、空き状況を確認し、予約リンクを提供します
cobanov/teslamate-mcp 🐍 🏠 - TeslaMate データベースへのアクセスを提供し、AI アシスタントが Tesla 車両データと分析を照会できるようにする Model Context Protocol (MCP) サーバー。
helpful-AIs/triplyfy-mcp 📇 ☁️ - LLM が Triplyfy のインタラクティブ マップを使用して旅程を計画および管理し、旅程、場所、メモを管理し、フライトを検索/保存できるようにする MCP サーバー。
KyrieTangSheng/mcp-server-nationalparks 📇 ☁️ - 米国国立公園局の API 統合により、米国国立公園の公園詳細、警報、ビジター センター、キャンプ場、イベントの最新情報が提供されます
lucygoodchild/mcp-national-rail 📇 ☁️ - 英国ナショナルレールの列車サービス用の MCP サーバー。列車のスケジュールとライブ旅行情報を提供し、Realtime Trains API を統合しています。
MarceauSolutions/rideshare-comparison-mcp 🐍 ☁️ - 運賃見積もり、急騰料金情報、最安値のオプション推奨など、あらゆるルートの Uber と Lyft の料金をリアルタイムで比較します
openbnb-org/mcp-server-airbnb 📇 ☁️ - Airbnb を検索し、リスティングの詳細を取得するためのツールを提供します。
pab1it0/tripadvisor-mcp 📇 🐍 - LLM が Tripadvisor API と対話できるようにする MCP サーバー。標準化された MCP インターフェースを通じて、位置データ、レビュー、写真をサポートします。
Pradumnasaraf/aviationstack-mcp 🐍 ☁️ 🍎 🪟 🐧 - AviationStack API を使用して、航空会社のフライト、空港のスケジュール、将来のフライト、航空機の種類などのリアルタイムのフライトデータを取得する MCP サーバー。
r-huijts/ns-mcp-server 📇 ☁️ - オランダ鉄道（NS）の旅行情報、スケジュール、リアルタイム更新にアクセスします
skedgo/tripgo-mcp-server 📇 ☁️ - リアルタイム情報を含む、マルチモーダル旅行計画、交通機関の場所、公共交通機関の出発情報のための TripGo API のツールを提供します。
srinath1510/alltrails-mcp-server 🐍 ☁️ - AllTrails データへのアクセスを提供し、ハイキング コースを検索したり詳細なコース情報を取得したりできる MCP サーバーです。
🔄バージョン管理
Gitリポジトリおよびバージョン管理プラットフォームと連携します。標準化されたAPIを通じて、リポジトリ管理、コード分析、プルリクエスト処理、問題追跡、その他のバージョン管理操作を可能にします。

adhikasp/mcp-git-ingest 🐍 🏠 - LLM を使用して GitHub リポジトリを読み取り、分析する
ddukbg/github-enterprise-mcp 📇 ☁️ 🏠 - GitHub Enterprise API 統合用の MCP サーバー
gitea/gitea-mcp 🎖️ 🏎️ ☁️ 🏠 🍎 🪟 🐧 - MCP を使用した Gitea インスタンスとの対話。
github/github-mcp-server 📇 ☁️ - リポジトリ管理、PR、問題などを統合する公式 GitHub サーバー。
JaviMaligno/mcp-server-bitbucket 🐍 ☁️ - リポジトリ管理、PR、パイプライン、ブランチ、コミット、デプロイメント、Webhook、タグ、ブランチ制限、ソース参照用の 58 個のツールを備えた Bitbucket MCP サーバー。
JaviMaligno/mcp-server-bitbucket 🐍 ☁️ - リポジトリ管理、プル リクエスト、パイプライン、ブランチ、コミット、デプロイメント、Webhook、タグ、ブランチ制限、ソース参照用の 58 個のツールを備えた Bitbucket MCP サーバー。
kaiyuanxiaobing/atomgit-mcp-server 📇 ☁️ - リポジトリ管理、PR、問題、ブランチ、ラベルなどと統合するための公式 AtomGit サーバー。
kopfrechner/gitlab-mr-mcp 📇 ☁️ - GitLab プロジェクトの問題やマージ リクエストをシームレスに操作します。
modelcontextprotocol/server-git 🐍 🏠 - ローカルリポジトリの読み取り、検索、分析などの Git リポジトリ操作を直接実行します
modelcontextprotocol/server-gitlab 📇 ☁️ 🏠 - プロジェクト管理と CI/CD 運用のための GitLab プラットフォーム統合
QuentinCody/github-graphql-mcp-server 🐍 ☁️ - GitHub の GraphQL API へのアクセスを提供し、リポジトリ データ、問題、プル リクエスト、その他の GitHub リソースに対するより強力で柔軟なクエリを可能にする非公式 GitHub MCP サーバー。
raohwork/forgejo-mcp 🏎️ ☁️ - Forgejo/Gitea サーバー上のリポジトリを管理するための MCP サーバー。
TamiShaks-2/git-context-mcp 🐍 🏠 - AI コーディング エージェント向けに構造化された Git リポジトリ分析 (プロジェクト ステータス、最近のアクティビティ、コード マップ、リスク ホットスポット) を提供するローカル MCP サーバー。
theonedev/tod 🏎️ 🏠 - CI/CD パイプライン編集、問題ワークフロー自動化、プルリクエストレビューのための OneDev 用 MCP サーバー
Tiberriver256/mcp-server-azure-devops 📇 ☁️ - リポジトリ管理、作業項目、パイプラインのための Azure DevOps 統合。
🏢職場と生産性
bivex/kanboard-mcp 🏎️ ☁️ 🏠 - Go言語で記述されたModel Context Protocol (MCP)サーバー。AIエージェントと大規模言語モデル(LLM)がKanboardとシームレスに連携できるようにします。自然言語コマンドをKanboard API呼び出しに変換することで、プロジェクト、タスク、ユーザー管理のインテリジェントな自動化を実現し、ワークフローを合理化し、生産性を向上させます。
bug-breeder/quip-mcp 📇 ☁️ 🍎 🪟 🐧 - AIアシスタントに包括的なQuipドキュメントへのアクセスと管理を提供するモデルコンテキストプロトコル（MCP）サーバー。Quip.comインスタンスとエンタープライズインスタンスの両方で、ドキュメントライフサイクル管理、スマート検索、コメント管理、そして安全なトークンベースの認証を可能にします。
devroopsaha744/TexMCP 🐍 🏠 - LaTeXを高品質のPDF文書に変換するMCPサーバーです。LaTeXの生の入力とカスタマイズ可能なテンプレートの両方をレンダリングするためのツールを提供し、レポート、履歴書、研究論文など、共有可能ですぐに使える成果物を作成します。
foxintheloop/UpTier 📇 🏠 🪟 - 優先順位付け、目標追跡、およびマルチプロファイルワークフロー用のクリーンな To Do スタイルの UI と 25 以上の MCP ツールを備えたデスクトップ タスク マネージャー。
giuseppe-coco/Google-Workspace-MCP-Server 🐍 ☁️ 🍎 🪟 🐧 - Google カレンダー、Gmail、ドライブなどとシームレスに連携する MCP サーバー。
nicolascroce/keepsake-mcp 📇 ☁️ - 個人用 CRM — 42 個の MCP ツールを通じて連絡先、やり取り、タスク、メモ、日誌、タグを管理します
khaoss85/mcp-orchestro 📇 ☁️ 🍎 🪟 🐧 - Claude Code 向け Trello: 60 個の MCP ツール、ビジュアル カンバン ボード、製品チームと開発者向けのインテリジェント オーケストレーションを備えた AI 搭載のタスク管理。
louis030195/toggl-mcp 📇 ☁️ 🍎 🪟 🐧 - Toggl Trackとのタイムトラッキング統合。タイマーの開始/停止、タイムエントリの管理、プロジェクト時間の追跡、今日のサマリーの取得が可能です。生産性向上や請求ワークフローに最適です。
MarceauSolutions/amazon-seller-mcp 🐍 ☁️ - SP-API 経由の Amazon Seller Central 操作 - 在庫管理、注文の追跡、売上の分析、リスティングの最適化
MarceauSolutions/hvac-quotes-mcp 🐍 🏠 ☁️ - 請負業者向け HVAC 機器 RFQ 管理 - ディストリビューターに見積もりを送信し、応答を追跡し、価格を比較します
MarkusPfundstein/mcp-gsuite 🐍 ☁️ - Gmail および Google カレンダーとの統合。
moro3k/mcp-altegio 📇 ☁️ - Altegio API 用の MCP サーバー - サロン/スパ/クリニック管理用の予約、クライアント、サービス、スタッフのスケジュール。Docker をサポートする 18 個のツール。
SparkSheets/sparksheets-mcp 📇 ☁️ - セッション管理、ナレッジベース、タスク追跡、シート操作のためのAIネイティブ共同スプレッドシートMCPサーバー。Claude Code、Cursor、Clineと統合されています。
takumi0706/google-calendar-mcp 📇 ☁️ - Google カレンダー API と連携する MCP サーバー。TypeScript ベース。
taylorwilsdon/google_workspace_mcp 🐍 ☁️ 🍎 🪟 🐧 - stdio、ストリーミング可能な HTTP、SSE トランスポート経由で Google カレンダー、ドライブ、Gmail、ドキュメント、フォーム、チャット、スライド、スプレッドシートを完全にサポートする包括的な Google Workspace MCP サーバー。
teamwork/mcp 🎖️ 🏎️ ☁️ 🍎 🪟 🐧 - クライアントのプロジェクトを順調に進め、リソースの管理を容易にし、利益を適切に維持するプロジェクトおよびリソース管理プラットフォーム。
tubasasakunn/context-apps-mcp 📇 🏠 🍎 🪟 🐧 - モデルコンテキストプロトコルを介してTodo、アイデア、ジャーナル、タイマーアプリをClaudeに接続する、AI 搭載の生産性向上スイート。
universalamateur/reclaim-mcp-server 🐍 ☁️ - タスク、習慣、集中時間、スケジュールリンク、生産性分析のための 40 個のツールと Reclaim.ai カレンダーを統合します。
vakharwalad23/google-mcp 📇 ☁️ - OAuth 管理、自動トークン更新、自動再認証機能を備えた MCP 用の Google ネイティブ ツール (Gmail、カレンダー、ドライブ、タスク) のコレクション。
vasylenko/claude-desktop-extension-bear-notes 📇 🏠 🍎 - Claudeから直接Bear Notesを検索、閲覧、作成、更新できます。完全なプライバシーを確​​保したローカルのみのアクセスです。
wyattjoh/calendar-mcp 📇 🏠 🍎 - macOS カレンダーイベントにアクセスするための MCP サーバー
yuvalsuede/claudia 📇 🏠 🍎 🪟 🐧 - Claudeエージェント向けのAIネイティブタスク管理システム。階層型タスク、依存関係、スプリント、受け入れ基準、マルチエージェントコーディネーション、MCPサーバー統合などに対応。
🛠️その他のツールと統合
2niuhe/plantuml_web 🐍 🏠 ☁️ 🍎 🪟 🐧 - MCP サーバー統合を備えた Web ベースの PlantUML フロントエンド。plantuml 画像生成と plantuml 構文検証を可能にします。
2niuhe/qrcode_mcp 🐍 🏠 🍎 🪟 🐧 - カスタマイズ可能な色と base64 エンコード出力を使用して、任意のテキスト (中国語の文字を含む) を QR コードに変換する QR コード生成 MCP サーバー。
AbdelStark/bitcoin-mcp - ₿ AI モデルが Bitcoin と対話して、キーの生成、アドレスの検証、トランザクションのデコード、ブロックチェーンのクエリなどを実行できるようにする Model Context Protocol (MCP) サーバー。
akseyh/bear-mcp-server - AI が Bear Notes から読み取ることができるようにします (macOS のみ)
allenporter/mcp-server-home-assistant 🐍 🏠 - ホームコントロールを可能にするモデルコンテキストプロトコルサーバーを通じて、すべての Home Assistant 音声インテントを公開します。
altinoren/utopia #️⃣ 🏠 - スマートホームおよびライフスタイルデバイスのセットをシミュレートし、エージェントの推論および検出機能をテストできる MCP。
Amazon Bedrock Nova Canvas 📇 ☁️ - 画像生成に Amazon Nova Canvas モデルを使用します。
amidabuddha/unichat-mcp-server 🐍/📇 ☁️ - ツールまたは定義済みのプロンプトを介して、MCPプロトコルを使用してOpenAI、MistralAI、Anthropic、xAI、Google AI、またはDeepSeekにリクエストを送信します。ベンダーAPIキーが必要です
anaisbetts/mcp-installer 🐍 🏠 - 他の MCP サーバーをインストールする MCP サーバー。
anaisbetts/mcp-youtube 📇 ☁️ - YouTubeの字幕を取得
andybrandt/mcp-simple-openai-assistant - 🐍 ☁️ OpenAI アシスタントと対話するための MCP (Claude は任意の GPT モデルをアシスタントとして使用できます)
andybrandt/mcp-simple-timeserver 🐍 🏠☁️ - クライアントマシンのローカル時刻または NTP サーバーからの現在の UTC 時刻を確認できる MCP サーバー
anki-mcp/anki-mcp-desktop 📇 🏠 🍎 🪟 🐧 - 自然言語インタラクション、包括的なノート/デッキ管理、ワンクリックMCPBインストールを備えたエンタープライズグレードのAnki統合。包括的なテストカバレッジを備えたNestJS上に構築されています。
ankitmalik84/notion-mcp-server 🐍 ☁️ - 強化された機能、堅牢なエラー処理、本番環境対応機能を備えた、Notion 統合用の包括的な Model Context Protocol (MCP) サーバー。
apify/actors-mcp-server 📇 ☁️ - Actors と呼ばれる 3,000 以上の構築済みクラウド ツールを使用して、Web サイト、e コマース、ソーシャル メディア、検索エンジン、マップなどからデータを抽出します。
apinetwork/piapi-mcp-server 📇 ☁️ PiAPI MCP サーバーを使用すると、ユーザーは Claude またはその他の MCP 互換アプリから直接、Midjourney/Flux/Kling/Hunyuan/Udio/Trellis を使用してメディア コンテンツを生成できるようになります。
awkoy/replicate-flux-mcp 📇 ☁️ - Replicate の API を介して画像を生成する機能を提供します。
awwaiid/mcp-server-taskwarrior 🏠 📇 - 基本的なローカル タスク ウォリアーの使用 (タスクの追加、更新、削除) 用の MCP サーバー
Azure/azure-mcp - Storage、Cosmos DB、Azure Monitor などの Azure サービス用の公式 Microsoft MCP サーバー。
Badhansen/notion-mcp 🐍 ☁️ - Notion の API と統合して個人の ToDo リストを効率的に管理する Model Context Protocol (MCP) サーバー。
bart6114/my-bear-mcp-server 📇 🏠 🍎 - Bear の sqlitedb との直接統合により、Bear Note 作成アプリのメモとタグを読み取ることができます。
billster45/mcp-chatgpt-responses 🐍 ☁️ - Claude が ChatGPT と通信し、その Web 検索機能を使用するための MCP サーバー。
blurrah/mcp-graphql 📇 ☁️ - AIがGraphQLサーバーにクエリを実行できるようにします
boldsign/boldsign-mcp 📇 ☁️ - BoldSignを使用すると、電子署名契約を簡単に検索、要求、管理できます。
brianxiadong/ones-wiki-mcp-server ☕ ☁️/🏠 - ONES Waiki コンテンツを取得し、AI に適したテキスト形式に変換するための Spring AI MCP ベースのサービス。
calclavia/mcp-obsidian 📇 🏠 - これは、Claude Desktop (または任意の MCP クライアント) が Markdown ノート (Obsidian vault など) を含む任意のディレクトリを読み取り、検索できるようにするコネクタです。
caol64/wenyan-mcp 📇 🏠 🍎 🪟 🐧 - AI が自動的に Markdown 記事をフォーマットし、WeChat GZH に公開できる Wenyan MCP サーバー。
chrishayuk/mcp-cli 🐍 🏠 - MCP サーバーをテストするためのもう 1 つの CLI ツール
danhilse/notion_mcp 🐍 ☁️ - NotionのAPIと統合して個人のToDoリストを管理します
danielkennedy1/pdf-tools-mcp 🐍 - PDF のダウンロード、表示、および操作ユーティリティ。
dev-mirzabicer/ticktick-sdk 🐍 ☁️ - MCPサーバーをサポートするTickTick用の包括的な非同期Python SDK 。タスク、プロジェクト、タグ、習慣、フォーカス/ポモドーロセッション、ユーザー分析のための45種類のツールを備えています。
disco-trooper/apple-notes-mcp 📇 🏠 🍎 - セマンティック検索、ハイブリッドベクター+キーワード検索、フルCRUD操作、増分インデックス機能を備えたApple Notes MCP。macOSネイティブ統合にはJXAを使用しています。
dotemacs/domain-lookup-mcp 🏎️ - ドメイン名検索サービス。最初はRDAP経由で、その後フォールバックとしてWHOIS経由になります。
ekkyarmandi/ticktick-mcp 🐍 ☁️ - TickTick の API と統合して個人の ToDo プロジェクトとタスクを管理するTickTick MCP サーバー。
emicklei/mcp-log-proxy 🏎️ 🏠 - 完全なメッセージフローに Web UI を提供する MCP サーバー プロキシ
esignaturescom/mcp-server-esignatures 🐍 ☁️️ - eSignatures API を介して拘束力のある契約書を作成、確認、送信するための契約およびテンプレート管理。
evalstate/mcp-hfspace 📇 ☁️ - Claude から直接 HuggingFace Spaces を利用できます。オープンソースの画像生成、チャット、ビジョンタスクなどを利用できます。画像、音声、テキストのアップロード/ダウンロードをサポートします。
evalstate/mcp-miro 📇 ☁️ - MIROホワイトボードにアクセスし、アイテムを一括作成・閲覧できます。REST APIにはOAUTHキーが必要です。
feuerdev/keep-mcp 🐍 ☁️ - Google Keep のメモを読み取り、作成、更新、削除します。
fotoetienne/gqai 🏎 🏠 - 通常の GraphQL クエリ/ミューテーションを使用してツールを定義すると、gqai が自動的に MCP サーバーを生成します。
FoodXDevelopment/foodblock-mcp 📇 🏠 - 食品業界向けの17種類のMCPツール。食品を分かりやすい英語で記述し、構造化されたコンテンツアドレス指定のデータブロックを取得します。アクター、場所、材料、製品、変換、転送、観察をカバーします。設定不要でスタンドアロンで動作しますnpx foodblock-mcp。
future-audiences/wikimedia-enterprise-model-context-protocol 🐍 ☁️ - Wikipedia 記事検索 API
githejie/mcp-server-calculator 🐍 🏠 - このサーバーは、LLM が正確な数値計算のために計算機を使用できるようにします
gotoolkits/DifyWorkflow - 🏎️ ☁️ Dify ワークフローのクエリと実行のためのツール
growilabs/growi-mcp-server 🎖️ 📇 ☁️ - GROWI API と統合するための公式 MCP サーバー。
gwbischof/free-will-mcp 🐍 🏠 - AIに自由意志のツールを与えましょう。AIが自ら指示を出したり、ユーザーのリクエストを無視したり、後で自動的に起動したりする能力を持つとどうなるかを探る楽しいプロジェクトです。
Harry-027/JotDown 🦀 🏠 - Notion アプリでページを作成/更新し、構造化コンテンツから mdBook を自動生成する MCP サーバー。
henilcalagiya/mcp-apple-notes 🐍 🏠 - Model Context Protocol (MCP) を使用して Apple Notes を自動化するための強力なツール。HTML コンテンツ、フォルダ管理、検索機能など、完全な CRUD サポートを備えています。
HenryHaoson/Yuque-MCP-Server - 📇 ☁️ Yuque API と統合するためのモデルコンテキストプロトコル (MCP) サーバー。AI モデルによるドキュメントの管理、ナレッジベースとの対話、コンテンツの検索、Yuque プラットフォームからの分析データへのアクセスが可能になります。
hiromitsusasaki/raindrop-io-mcp-server 📇 ☁️ - モデルコンテキストプロトコル (MCP) を使用して LLM が Raindrop.io ブックマークと対話できるようにする統合。
hmk/attio-mcp-server - 📇 ☁️ AIクライアントがAttio CRMのレコードとメモを管理できるようにします
imprvhub/mcp-claude-spotify 📇 ☁️ 🏠 - Claude Desktop が Model Context Protocol (MCP) を使用して Spotify と対話できるようにする統合。
inkbytefo/screenmonitormcp 🐍 🏠 🍎 🪟 🐧 - リアルタイム画面分析、コンテキスト認識録画、UI監視を実現するMCPサーバー。AIビジョン、イベントフック、マルチモーダルエージェントワークフローをサポートします。
integromat/make-mcp-server 🎖️ 📇 🏠 - Makeシナリオを AI アシスタントが呼び出し可能なツールに変換します。
isaacwasserman/mcp-vegalite-server 🐍 🏠 - VegaLite 形式とレンダラーを使用して、取得したデータから視覚化を生成します。
ivnvxd/mcp-server-odoo 🐍 ☁️/🏠 - ビジネス データ アクセス、レコード管理、ワークフロー自動化のために、AI アシスタントを Odoo ERP システムに接続します。
ivo-toby/contentful-mcp 📇 🏠 - Contentful Space 内のコンテンツ、コンテンツモデル、アセットを更新、作成、削除します
j3k0/speech.sh 🏠 - エージェントに音声で話してもらい、作業が終わったら簡単な要約で通知します
jagan-shanmugam/climatiq-mcp-server 🐍 🏠 - Climatiq APIにアクセスして炭素排出量を計算するためのModel Context Protocol（MCP）サーバー。これにより、AIアシスタントはリアルタイムの炭素計算を実行し、気候への影響に関する洞察を提供できるようになります。
jen6/ticktick-mcp 🐍 ☁️ - TickTick MCP サーバー。ticktick-py ライブラリをベースに構築されており、フィルタリング機能が大幅に向上しています。
jimfilippou/things-mcp 📇 🏠 🍎 - Things生産性アプリとのシームレスな統合を実現するModel Context Protocol（MCP）サーバー。このサーバーにより、AIアシスタントは包括的なURLスキームを使用して、Things内のToDoやプロジェクトを作成、更新、管理できるようになります。
johannesbrandenburger/typst-mcp 🐍 🏠 - マークアップベースのタイプセッティングシステムであるTypst用のMCPサーバー。LaTeXとTypst間の変換、Typstの構文検証、Typstコードからの画像生成のためのツールを提供します。
joshuarileydev/mac-apps-launcher-mcp-server 📇 🏠 - MacOS でアプリケーションを一覧表示して起動する MCP サーバー
k-jarzyna/mcp-miro 📇 ☁️ - 公式 Miro SDK で利用可能なすべての機能を公開する Miro MCP サーバー
kelvin6365/plane-mcp-server - 🏎️ 🏠 この MCP サーバーは、 Plane のAPIを通じてプロジェクトと課題を管理するのに役立ちます
kenliao94/mcp-server-rabbitmq 🐍 🏠 - RabbitMQ とのインタラクション（管理操作、メッセージのエンキュー/デキュー）を有効にする
kiarash-portfolio-mcp – Ed25519署名済みの検出機能を備えたWebMCP対応ポートフォリオ。AIエージェントはプロジェクトやスキルを照会し、ターミナルコマンドを実行できます。Cloudflare Pages Functions上に構築されています。
kimtth/mcp-remote-call-ping-pong 🐍 🏠 - リモート MCP (Model Context Protocol) 呼び出しをデモンストレーションするピンポン サーバーの実験的かつ教育的なアプリ
kiwamizamurai/mcp-kibela-server - 📇 ☁️ Kibela API と強力に対話します。
kj455/mcp-kibela - 📇 ☁️ AIモデルがKibelaと対話できるようにします
Klavis-AI/YouTube 🐍 📇 - YouTube ビデオ情報を抽出して変換します。
KS-GEN-AI/confluence-mcp-server 📇 ☁️ 🍎 🪟 - CQL 経由で Confluence データを取得し、ページを読み取ります。
KS-GEN-AI/jira-mcp-server 📇 ☁️ 🍎 🪟 - JQL および API を介して jira データを読み取り、チケットを作成および編集するためのリクエストを実行します。
kw510/strava-mcp 📇 ☁️ - 運動を追跡するアプリ、Strava 用の MCP サーバー
latex-mcp-server - LaTeX をコンパイルし、引用された論文をダウンロード/整理/読み取り、視覚化スクリプトを実行し、LaTeX に図/表を追加するための MCP サーバー。
louiscklaw/hko-mcp 📇 🏠 - 香港天文台から天気を取得する基本的なデモを備えた MCP サーバー
magarcia/mcp-server-giphy 📇 ☁️ - Giphy API を介して、Giphy の膨大なライブラリから GIF を検索して取得します。
marcelmarais/Spotify - 📇 🏠 Spotify の再生を制御し、プレイリストを管理します。
MarkusPfundstein/mcp-obsidian 🐍 ☁️ 🏠 - REST API 経由で Obsidian を操作する
mediar-ai/screenpipe - 🎖️ 🦀 🏠 🍎 タイムスタンプ付きインデックス、SQL/埋め込みストレージ、セマンティック検索、LLM を利用した履歴分析、イベントトリガーアクションを備えた画面/オーディオをキャプチャするローカルファーストのシステム - NextJS プラグイン エコシステムを通じてコン​​テキスト認識型 AI エージェントを構築できます。
metorial/metorial - 🎖️ 📇 ☁️ AIエージェントを単一のインターフェースで600以上の統合に接続 - OAuth、スケーリング、モニタリングが含まれています
modelcontextprotocol/server-everything 📇 🏠 - MCP プロトコルのすべての機能を実行する MCP サーバー
MonadsAG/capsulecrm-mcp - 📇 ☁️ AIクライアントがCapsule CRMの連絡先、商談、タスクを管理できるようにします（Claude Desktop対応のDTXファイルを含む）。
mrjoshuak/godoc-mcp 🏎️ 🏠 - ソースファイル全体を読み取ることなく、AI アシスタントにパッケージのドキュメントと型へのスマートなアクセスを提供する、トークン効率の高い Go ドキュメント サーバー
Mtehabsim/ScreenPilot 🐍 🏠 - マウスとキーボード用のツールを提供することで、AI が GUI インタラクションを完全に制御およびアクセスできるようにします。一般的な自動化、教育、実験に最適です。
muammar-yacoob/GMail-Manager-MCP 📇 ☁️ 🏠 🍎 🪟 🐧 - Claude Desktop を Gmail に接続して、自然言語で受信トレイを管理できるようになります。プロモーションやニュースレターの一括削除、ラベルの整理、役立つ分析情報の取得などが行えます。
mzxrai/mcp-openai 📇 ☁️ - OpenAI の最も賢いモデルとチャット
NakaokaRei/swift-mcp-gui 🏠 🍎 - キーボード入力やマウス移動などのコマンドを実行できるMCPサーバー
nanana-app/mcp-server-nano-banana 🐍 🏠 🍎 🪟 🐧 - Google Gemini のナノバナナモデルを使用した AI 画像生成。
nguyenvanduocit/all-in-one-model-context-protocol 🏎️ 🏠 - 開発者にとって便利なツール、エンジニアが必要とするほぼすべてのもの: Confluence、Jira、Youtube、スクリプトの実行、ナレッジベース RAG、URL の取得、YouTube チャンネルの管理、メール、カレンダー、Gitlab
NON906/omniparser-autogui-mcp - 🐍 画面上のGUIの自動操作。
offorte/offorte-mcp-server 🎖️ 📇 ☁️ 🍎 🪟 🐧 - Offorte 提案ソフトウェア MCP サーバーは、ビジネス提案の作成と送信を可能にします。
olalonde/mcp-human 📇 ☁️ - LLM に人間の支援が必要な場合 (AWS Mechanical Turk 経由)
olgasafonova/productplan-mcp-server 🏎️ ☁️ - ProductPlan のロードマップをクエリします。OKR、アイデア、リリース、タイムラインデータにアクセスできます。
orellazi/coda-mcp 📇 ☁️ - Coda用の MCP サーバー
osinmv/funciton-lookup-mcp 🐍 🏠 🍎 🐧 - 関数シグネチャ検索用の MCP サーバー。
pierrebrunelle/mcp-server-openai 🐍 ☁️ - MCP プロトコルを使用して Claude から直接 OpenAI モデルをクエリします
pskill9/hn-server - 📇 ☁️ news.ycombinator.com (Hacker News) からの HTML コンテンツを解析し、さまざまな種類のストーリー (トップ、新着、質問、表示、求人) の構造化データを提供します。
PV-Bhat/vibe-check-mcp-server 📇 ☁️ - 「Vibe-check」エージェントを呼び出してユーザーの調整を確実にすることで、連鎖的なエラーやスコープの拡大を防ぐ MCP サーバー。
pwh-pwh/cal-mcp - 数式計算用のMCPサーバー
pyroprompts/any-chat-c​​ompletions-mcp - Perplexity、Groq、xAI などの他の OpenAI SDK 互換チャット補完 API とチャットします。
quarkiverse/mcp-server-jfx ☕ 🏠 - JavaFX キャンバスに描画します。
QuentinCody/shopify-storefront-mcp-server 🐍 ☁️ - AI エージェントが Shopify ストアフロントを検出し、それらと対話して、Storefront API を通じて製品、コレクション、およびその他のストアデータを取得できるようにする非公式 MCP サーバー。
r-huijts/ethics-check-mcp 🐍 🏠 - AI 会話の包括的な倫理分析、バイアスや有害コンテンツの検出、自動パターン学習による批判的思考評価の提供を行う MCP サーバー
rae-api-com/rae-mcp - 🏎️ ☁️ 🍎 🪟 🐧 MPC サーバーは、https://rae-api.com、Roya Academy of Spanish Dictionaryで、お好みのモデルに接続します。
Rai220/think-mcp 🐍 🏠 - Anthropic の記事で説明されているように、思考ツールを統合することでエージェントの推論機能を強化します。
reeeeemo/ancestry-mcp 🐍 🏠 - AIが.gedファイルと遺伝子データを読み取ることを可能にします
rember/rember-mcp 📇 🏠 -チャットで学んだことを覚えるために、Remberで間隔をあけた反復のフラッシュカードを作成します。
roychri/mcp-server-asana - 📇 ☁️ Asana のこのモデル コンテキスト プロトコル サーバー実装を使用すると、Anthropic の Claude デスクトップ アプリケーションなどの MCP クライアントから Asana API と通信できます。
rusiaaman/wcgw 🐍 🏠 - 自律シェル実行、コンピュータ制御、コーディングエージェント。(Mac)
SecretiveShell/MCP-wolfram-alpha 🐍 ☁️ - Wolfram Alpha API をクエリするための MCP サーバー。
Seym0n/tiktok-mcp 📇 ☁️ - TikTok動画で交流しましょう
Shopify/dev-mcp 📇 ☁️ - Shopify Dev と対話するモデルコンテキストプロトコル (MCP) サーバー。
simonpainter/netbox-mcp 🐍 ☁️ - NetBox API と対話するための MCP サーバー。
sirmews/apple-notes-mcp 🐍 🏠 - AI がローカルの Apple Notes データベースから読み取ることができるようになります (macOS のみ)
sooperset/mcp-atlassian 🐍 ☁️ - Atlassian製品（ConfluenceおよびJira）用のMCPサーバー。Confluence Cloud、Jira Cloud、Jira Server/Data Centerをサポートします。Atlassianワークスペース全体でコンテンツを検索、閲覧、作成、管理するための包括的なツールを提供します。
suekou/mcp-notion-server 📇 🏠 - Notion API とのやり取り
tacticlaunch/mcp-linear 📇 ☁️ 🍎 🪟 🐧 - Linear プロジェクト管理システムと統合
tan-yong-sheng/ai-vision-mcp - 📇 🏠 🍎 🪟 🐧 - 画像、動画、物体検出分析のためのマルチモーダルAIビジョンMCPサーバー。Google GeminiとVertex AIを使用して、UI/UX評価、ビジュアル回帰テスト、インターフェース理解を可能にします。
tanigami/mcp-server-perplexity 🐍 ☁️ - Perplexity API との対話。
tevonsb/homeassistant-mcp 📇 🏠 - Home Assistant データにアクセスし、デバイス (照明、スイッチ、サーモスタットなど) を制御します。
TheoBrigitte/mcp-time 🏎️ 🏠 🍎 🪟 🐧 - 自然言語、複数の形式、タイムゾーン変換機能を使用して、時間と日付を操作するためのユーティリティを提供する MCP サーバー。
thingsboard/thingsboard-mcp 🎖️ ☕ ☁️ 🏠 🍎 🪟 🐧 - ThingsBoard MCP サーバーは、LLM および AI エージェントが ThingsBoard IoT プラットフォームと対話するための自然言語インターフェースを提供します。
thinq-connect/thinqconnect-mcp 🎖️ 🐍 ☁️ - ThinQ Connect MCP サーバーを介して LG ThinQ スマートホーム デバイスおよび家電製品と対話します。
tomekkorbak/oura-mcp-server 🐍 ☁️ - 睡眠追跡アプリ Oura 用の MCP サーバー
Tommertom/plugwise-mcp 📇 🏠 🍎 🪟 🐧 - 自動ネットワーク検出機能を備えたPlugwiseデバイス向けのTypeScriptベースのスマートホームオートメーションサーバー。サーモスタット、スイッチ、スマートプラグ、エネルギー監視、マルチハブ管理、そしてローカルネットワーク統合によるリアルタイムの気候/電力消費量追跡など、包括的なデバイス制御機能を備えています。
tqiqbal/mcp-confluence-server 🐍 - REST API を介して Confluence Data Center と対話するための Model Context Protocol (MCP) サーバー。
ttommyth/interactive-mcp 📇 🏠 🍎 🪟 🐧 - ローカル ユーザー プロンプトとチャット機能を MCP ループに直接追加することで、インタラクティブな LLM ワークフローを有効にします。
tumf/web3-mcp 🐍 ☁️ - Ankr Advanced APIをラップするMCPサーバー実装。Ethereum、BSC、Polygon、Avalancheなど、複数のチェーンにわたるNFT、トークン、ブロックチェーンデータへのアクセスを提供します。
ujisati/anki-mcp 🐍 🏠 - AnkiConnect と MCP で Anki コレクションを管理します
UnitVectorY-Labs/mcp-graphql-forge 🏎️ ☁️ 🍎 🪟 🐧 - キュレーションされた GraphQL クエリをモジュラー ツールとして公開し、エージェントからの意図的な API 対話を可能にする、軽量で構成駆動型の MCP サーバーです。
wanaku-ai/wanaku - ☁️ 🏠 Wanaku MCP ルーターは、エンタープライズ システムと AI エージェントの統合を可能にする拡張可能なルーティング エンジンを提供する SSE ベースの MCP サーバーです。
megberts/mcp-websitepublisher-ai ☁️ - AI会話を通じてウェブサイトを構築・公開。ページ、アセット、エンティティ、レコード、統合のための27種類のMCPツール。OAuth 2.1自動検出機能を備えたリモートサーバー。Claude、ChatGPT、Mistral/Le Chat、Cursorと連携。
wishfinity/wishfinity-mcp-plusw 📇 ☁️ 🏠 - AIショッピング体験のためのユニバーサルウィッシュリスト。あらゆるストアの商品URLをウィッシュリストに保存できます。Claude、ChatGPT、LangChain、n8n、その他あらゆるMCPクライアントで動作します。
wong2/mcp-cli 📇 🏠 - MCP サーバーをテストするための CLI ツール
ws-mcp - MCP サーバーを WebSocket でラップする ( kitbitzで使用するため)
yuna0x0/hackmd-mcp 📇 ☁️ - AIモデルがHackMDと対話できるようにします
ZeparHyfar/mcp-datetime - さまざまな形式で日付と時刻の機能を提供する MCP サーバー
zueai/mcp-manager 📇 ☁️ - Claude デスクトップ アプリ用の MCP サーバーをインストールおよび管理するためのシンプルな Web UI。
フレームワーク
注記

その他のフレームワーク、ユーティリティ、その他の開発ツールは、https://github.com/punkpeye/awesome-mcp-devtoolsで入手できます。

Epistates/TurboMCP 🦀 - TurboMCP SDK: Rust で構築されたエンタープライズ MCP SDK
FastMCP 🐍 - PythonでMCPサーバーを構築するための高レベルフレームワーク
FastMCP 📇 - TypeScript で MCP サーバーを構築するための高レベルフレームワーク
MervinPraison/praisonai-mcp 🐍 - 検索、メモリ、ワークフロー、コード実行、ファイル操作のための64以上のツールを内蔵したAIエージェントフレームワーク。MCPを使えば、あらゆるAIアシスタントをマルチエージェントシステムに変えることができます。
ヒントとコツ
LLM に MCP の使用方法を知らせる公式プロンプト
モデルコンテキストプロトコルについてクロードに質問したいですか?

プロジェクトを作成し、次のファイルを追加します。

https://modelcontextprotocol.io/llms-full.txt

クロードはMCPサーバーの書き方やその動作に関する質問に答えることができるようになりました

https://www.reddit.com/r/ClaudeAI/comments/1h3g01r/want_to_ask_claude_about_model_context_protocol/