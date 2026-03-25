# CUDA 12.1 対応ベースイメージ（CUDA 13.1 環境でも互換性あり）
FROM nvidia/cuda:12.1.0-cudnn8-runtime-ubuntu22.04

# Python 3.11 のインストール
RUN apt-get update && apt-get install -y \
    python3.11 \
    python3.11-dev \
    python3-pip \
    git \
    && rm -rf /var/lib/apt/lists/*

# python3.11 を python として使用
RUN update-alternatives --install /usr/bin/python python /usr/bin/python3.11 1 \
    && update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.11 1

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# プロジェクト一式をコピー
COPY . .

RUN pip install --upgrade pip \
    && pip install -e . \
    && pip install -r requirements-dev.txt

CMD ["bash"]
