# Github MCP

A Model Context Protocol (MCP) server that allows AI assistants to interact with your GitHub account.

## Features

- **List Repositories**: View your GitHub repositories (including private ones) via the `list_repos` tool.

## Prerequisites

- Python 3.13+
- A GitHub Personal Access Token (PAT) with appropriate permissions.

## Setup

1. **Environment Variables**:
   Create a `.env` file in the root directory and add your GitHub token:

   ```env
   GITHUB_TOKEN=your_github_token_here
   ```

2. **Installation**:
   This project uses `uv`. Install dependencies:

   ```bash
   uv sync
   ```

## Usage

You can run the server using:

```bash
uv run python app/main.py
```

The server will be active on `http://127.0.0.1:8000`.
