from mcp.server.fastmcp import FastMCP
import warnings
import os
import requests
from dotenv import load_dotenv
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic_settings")

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_API = "https://api.github.com"

def _headers() -> dict:
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


mcp = FastMCP("github-mcp", host="0.0.0.0", port=8000)

@mcp.tool()
def list_repos() -> list[dict]:
    """List repositories for the authenticated user (includes private)."""
    resp = requests.get(
        f"{GITHUB_API}/user/repos",
        headers=_headers(),
        params={"per_page": 100, "sort": "updated"},
    )
    resp.raise_for_status()
    return [{"name": r["name"], "url": r["html_url"], "private": r["private"]} for r in resp.json()]

mcp.run(transport="streamable-http")