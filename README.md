# Name（リポジトリ/プロジェクト/OSSなどの名前）

分かりやすくてカッコイイ名前をつける（今回は"hoge"という名前をつける）

"hoge"が何かを簡潔に紹介する

## DEMO

"hoge"の魅力が直感的に伝えわるデモ動画や図解を載せる

## Features

"hoge"のセールスポイントや差別化などを説明する

## Requirement

"hoge"を動かすのに必要なライブラリなどを列挙する

* huga 3.5.2
* hogehuga 1.0.2

## Installation（ライブラリとして利用する場合）

通常のPythonパッケージとしてインストールする場合は、PyPI公開後に以下のようにインストールできる想定です。

```bash
pip install hoge
```

（現時点ではテンプレート状態のため、実際のパッケージ名や公開方法は適宜変更してください）

## Usage（ライブラリとしての利用イメージ）

DEMOの実行方法など、"hoge"の基本的な使い方を説明するセクションです。ここではイメージのみを示します。

```bash
git clone https://github.com/yourusername/hoge.git
cd hoge
python -m hoge
```

## Note

### 開発環境セットアップ（Docker前提）

このリポジトリの開発環境は Docker を前提としています。ローカルの venv などは利用しません。

1. イメージのビルド

```bash
docker compose build
```

2. 開発用コンテナに入る

```bash
docker compose run --rm dev bash
```

3. コンテナ内での基本コマンド

```bash
# テスト実行
tox

# もしくは pytest のみ実行
pytest

# コード整形・Lint（必要に応じて）
pre-commit run --all-files
```

初回ビルド時に `pip install -e .` および `requirements-dev.txt` のインストールは Dockerfile 側で実行されるため、開発者は原則として上記の `docker compose` コマンドを利用するだけで環境構築が完了します。

### PyTorch を使った簡単な学習サンプルの実行

このリポジトリには、PyTorch を使った簡単な線形回帰の学習サンプルを用意しています。

```bash
docker compose run --rm dev python scripts/pytorch_example.py
```

実行時に、PyTorch のバージョンと `CUDA available` の真偽が表示されます。

#### GPU 利用について

- 本リポジトリの Docker イメージは **NVIDIA GPU（CUDA 12.1 対応）** を前提としています。
- ホスト側に **NVIDIA Container Toolkit** がインストールされていれば、自動的に GPU が認識され `CUDA available: True` と表示されます。
- NVIDIA Container Toolkit のインストール方法は [公式ドキュメント](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html) を参照してください。
- 動作確認環境:
  - GPU: NVIDIA GeForce RTX 3060
  - Driver Version: 591.44
  - CUDA Version: 13.1（互換性により CUDA 12.1 対応 PyTorch も動作します）

## Author

作成情報を列挙する

* 作成者
* 所属
* E-mail

## License
ライセンスを明示する

"hoge" is under [MIT license](https://en.wikipedia.org/wiki/MIT_License).

社内向けなら社外秘であることを明示してる

"hoge" is Confidential.
