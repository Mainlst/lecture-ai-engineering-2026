# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：

  `[glossary_search_glossary]`

- STEP 2 の [tool call]：

  ```text
  glossary_search_glossary({'query': '3レベル'})
  ```

- STEP 3 の [tool call]：

  ```text
  fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
  ```

- STEP 4 の [tool call]：

  ```text
  aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
  aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning in S3 buckets'})
  ```

- 気づき・疑問：

  ツールコールもチャットと同じくLLMでテキストを生成していることが気づいた。それが単なるテキストでなく命令として区別して認識できる仕組みが疑問に思った。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展

- やったこと：

  CodexのMCP サーバーの設定方法を公式ドキュメントで調べた。
  調べた設定方法を、演習で使った `app/mcp_servers.json` と比べた。

- 結果：

  **[Codexの MCPサーバーの設定方法](https://learn.chatgpt.com/ja-JP/docs/extend/mcp?surface=app)**（調査日：2026-11-30）

  `~/.codex/config.toml` またはプロジェクト単位の `.codex/config.toml` を編集する。

  設定ファイルに MCP サーバーごとの `[mcp_servers.<server-name>]` テーブルを記述する。

  **STDIO サーバー**

  - `command`（必須）：サーバーを起動するコマンド
  - `args`（任意）：サーバーに渡す引数
  - `env`（任意）：サーバーに設定する環境変数
  - `env_vars`（任意）：サーバーへの引き渡しを許可する環境変数
  - `cwd`（任意）：サーバー起動時の作業ディレクトリ

  `env_vars` には、変数名を文字列で指定するか、取得元を指定したオブジェクトを記述できる。

  ```toml
  env_vars = ["LOCAL_TOKEN", { name = "REMOTE_TOKEN", source = "remote" }]
  ```

  **app/mcp_servers.jsonの設定方法**

   JSON形式の設定ファイルを使用し、`mcpServers` オブジェクト内にMCPサーバーごとの設定を記述する。

  **STDIOサーバーの設定項目：**

  - `mcpServers`：MCPサーバーの設定をまとめるオブジェクト
  - `glossary`：MCPサーバーの名前
  - `command`：サーバーを起動するコマンド
  - `args`：サーバーに渡す引数

|項目|演習|Codex|
|---|---|---|
| 設定を書く場所 | app/mcp_servers.json |`~/.codex/config.toml` またはプロジェクト単位の `.codex/config.toml` |
| コマンドで起動する書き方 | `"command"`に名前を書く  |`"command"`に名前を書く|
| URL で接続する書き方 | `"url"` にURLを書く |`"url"` にURLを書く|
| 有効になる範囲 |  `app/mcp_servers.json` を読み込むMCPクライアントに限って有効 | `~/.codex/config.toml` に記入するとユーザー単位のプロジェクト全体、 `.codex/config.toml` に記入するとそのプロジェクト単位になる。|


- 気づき・疑問：

  両方とも`command`でサーバーを起動するコマンドを定義して、`args`でサーバーに渡す引数を定義するなど、同じ構造になっている。ただし演習では`.json`、Codexでは`.toml`と拡張子が違う。拡張子が違うと書き方の違い以外で何が変わるのか疑問に思った。
