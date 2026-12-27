# RAG on AWS

A production-style RAG application on Amazon Bedrock.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

    uv sync

`uv sync` creates `.venv`, installs the dependencies and writes `uv.lock`. Commit `uv.lock`.

## Everyday commands

    uv run python -m ragapp.ask "What is Amazon S3?"
    uv run pytest
    uv run ruff check .
    uv run ruff format .
    uv run mypy
