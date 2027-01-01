"""MCP server exposing Marcos Lozina's CV as tools.

Every answer carries a `source` pointer back to the CV, so the client can cite
where a fact comes from instead of trusting the model's memory.
"""

from mcp.server.fastmcp import FastMCP

from cv_mcp import data

mcp = FastMCP("marcos-lozina-cv")


def _exp_to_dict(exp: data.Experience) -> dict:
    return {
        "company": exp.company,
        "client": exp.client,
        "role": exp.role,
        "period": f"{exp.start} to {exp.end}",
        "bullets": list(exp.bullets),
        "tech": list(exp.tech),
        "source": f"{data.CV_SOURCE}#EXPERIENCE",
    }


@mcp.tool()
def get_profile() -> dict:
    """Name, headline, summary, languages, certifications and public links."""
    return {**data.PROFILE, "source": data.CV_SOURCE}


@mcp.tool()
def list_experience() -> dict:
    """All employers in order, with role and period. Use get_experience for details."""
    return {
        "positions": [
            {"company": e.company, "client": e.client, "role": e.role,
             "period": f"{e.start} to {e.end}"}
            for e in data.EXPERIENCE
        ],
        "source": f"{data.CV_SOURCE}#EXPERIENCE",
    }


@mcp.tool()
def get_experience(company: str) -> dict:
    """Details for one employer or client (case-insensitive partial match).

    Examples: "globant", "airline", "tenpo", "softplan". Globant appears twice (two clients),
    so a match can return several positions.
    """
    needle = company.strip().lower()
    matches = [
        e for e in data.EXPERIENCE
        if needle and (needle in e.company.lower() or (e.client and needle in e.client.lower()))
    ]
    if not matches:
        return {
            "error": f"No employer matches '{company}'.",
            "available": sorted({e.company for e in data.EXPERIENCE}),
        }
    return {"matches": [_exp_to_dict(e) for e in matches]}


@mcp.tool()
def search_projects(technology: str) -> dict:
    """Projects that use a technology or keyword (case-insensitive), e.g. "fastapi", "rag"."""
    needle = technology.strip().lower()
    hits = [
        {"name": p.name, "url": p.url, "summary": p.summary, "tech": list(p.tech),
         "source": f"{data.CV_SOURCE}#SELECTED-PROJECTS"}
        for p in data.PROJECTS
        if needle and (
            needle in p.name.lower()
            or needle in p.summary.lower()
            or any(needle in t.lower() for t in p.tech)
        )
    ]
    return {"query": technology, "projects": hits, "count": len(hits)}


def main() -> None:
    mcp.run()  # stdio transport: the client launches this process


if __name__ == "__main__":
    main()
