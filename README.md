# cv-mcp

> **A CV you can ask questions to.** Instead of skimming a PDF, an MCP-capable assistant queries this server and gets answers that **cite the CV section they came from**.

![Python](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![MCP](https://img.shields.io/badge/MCP-FastMCP%20v1-7c3aed)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9)

### At a glance

| | |
|---|---|
| **What** | An MCP server that serves a CV as four tools |
| **Answers** | Profile, employers, one employer in detail, projects by technology |
| **Traceable** | Every answer names the CV section it came from |
| **Private by design** | Public CV information only: no phone, no email |
| **Runs on** | Any MCP client over stdio (Claude Desktop, Claude Code, others) |

## What you can ask

| Tool | Returns |
|---|---|
| `get_profile()` | Name, headline, summary, languages, certifications, links |
| `list_experience()` | Employers in order, with role and period |
| `get_experience(company)` | Details for one employer or client (partial match: `"airline"`, `"tenpo"`) |
| `search_projects(technology)` | Projects that use a technology or keyword (`"fastapi"`, `"rag"`) |

Every answer includes a `source` field pointing to the section of the Markdown CV it came from.

## Quick start

```bash
git clone https://github.com/marcoslozina/cv-mcp.git
cd cv-mcp
uv sync                              # needs Python 3.12+
uv run python -m cv_mcp.server       # starts the stdio server
```

## Connect it to a client

Add this to Claude Desktop's `claude_desktop_config.json`, replacing the path with your own:

```json
{
  "mcpServers": {
    "marcos-lozina-cv": {
      "command": "uv",
      "args": ["run", "--directory", "/ABSOLUTE/PATH/TO/cv-mcp", "python", "-m", "cv_mcp.server"]
    }
  }
}
```

## Tests

```bash
uv run pytest
```

The **drift check** (does `data.py` still match the Markdown CV?) only runs when you point it at the Markdown source. Without that variable it is skipped:

```bash
CV_MD_PATH=/path/to/AI_Engineer_Fullstack_Content.md uv run pytest
```

## Keeping the data in sync

- The human-readable source of truth is `AI_Engineer_Fullstack_Content.md`. It is **not** part of this repo.
- The structured data the server serves lives in `cv_mcp/data.py`. When the CV changes, update `data.py` too.
- The drift check fails if a company or project in `data.py` no longer appears in the Markdown file.

## Privacy

Only public CV information is exposed. `data.py` contains no phone number and no email address.

## Tech stack

| Area | Tools |
|---|---|
| Language | Python 3.12+ |
| Protocol | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) `mcp>=1.2.0,<2` (pinned to v1 because the code uses `FastMCP`) |
| Packaging | uv |
| Tests | pytest, with a drift check against the Markdown CV |

## License

MIT. See [LICENSE](LICENSE).
