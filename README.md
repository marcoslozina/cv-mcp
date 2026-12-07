# cv-mcp

Marcos Lozina's CV exposed as [MCP](https://modelcontextprotocol.io) tools. Instead of reading a PDF, an MCP-capable assistant asks this server targeted questions and gets answers that cite the CV section they came from.

## Tools

- `get_profile()`: name, headline, summary, languages, certifications, links.
- `list_experience()`: employers in order with role and period.
- `get_experience(company)`: details for one employer or client (partial match, e.g. `"latam"`, `"tenpo"`).
- `search_projects(technology)`: projects that use a technology or keyword (e.g. `"fastapi"`, `"rag"`).

Every answer includes a `source` field pointing to the Markdown CV.

## Run

```bash
cd cv/mcp-server
uv sync
uv run pytest        # tests, including a check that data matches the Markdown CV
uv run python -m cv_mcp.server   # starts the stdio server
```

## Connect a client

Claude Desktop (`claude_desktop_config.json`), replacing the path with your own:

```json
{
  "mcpServers": {
    "marcos-lozina-cv": {
      "command": "uv",
      "args": ["run", "--directory", "/ABSOLUTE/PATH/TO/cv/mcp-server", "python", "-m", "cv_mcp.server"]
    }
  }
}
```

## Keeping it in sync

The source of truth for the human-readable CV is `cv/empresa/AI_Engineer_Fullstack_Content.md`. The structured data lives in `cv_mcp/data.py`. When the CV changes, update `data.py` too. The test suite fails if a company or project listed in `data.py` no longer appears in the Markdown file.

## Scope

Only public CV information is exposed. No phone number, no email, no private data.
