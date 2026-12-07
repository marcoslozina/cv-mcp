import os
from pathlib import Path

import pytest

from cv_mcp import data
from cv_mcp.server import get_experience, get_profile, list_experience, search_projects

# The Markdown CV lives in a private repo, so this public repo
# cannot read it by default. Point CV_MD_PATH at it to run the drift checks locally.
_cv_env = os.environ.get("CV_MD_PATH")
CV_MD = Path(_cv_env) if _cv_env else Path("/nonexistent")
needs_cv = pytest.mark.skipif(
    not CV_MD.is_file(),
    reason="set CV_MD_PATH to AI_Engineer_Fullstack_Content.md to run drift checks",
)


@needs_cv
def test_every_company_and_client_is_in_the_markdown_cv():
    text = CV_MD.read_text(encoding="utf-8")
    for exp in data.EXPERIENCE:
        assert exp.company in text, f"{exp.company} missing from {CV_MD.name}"
        if exp.client:
            assert exp.client in text, f"{exp.client} missing from {CV_MD.name}"


@needs_cv
def test_every_project_is_in_the_markdown_cv():
    text = CV_MD.read_text(encoding="utf-8")
    for project in data.PROJECTS:
        assert project.name in text, f"{project.name} missing from {CV_MD.name}"


def test_profile_has_source_pointer():
    result = get_profile()
    assert result["source"] == data.CV_SOURCE
    assert result["name"] == "Marcos Raimundo Lozina"


def test_list_experience_keeps_chronological_order_and_count():
    positions = list_experience()["positions"]
    assert len(positions) == len(data.EXPERIENCE) == 6
    assert positions[0]["company"] == "Svitla Systems"


def test_get_experience_by_client_name_finds_globant_latam():
    result = get_experience("latam")
    assert len(result["matches"]) == 1
    assert result["matches"][0]["client"] == "LATAM Airlines"


def test_get_experience_globant_returns_both_positions():
    result = get_experience("globant")
    assert len(result["matches"]) == 2


def test_get_experience_unknown_returns_available_list():
    result = get_experience("acme")
    assert "error" in result
    assert "Tenpo" in result["available"]


def test_get_experience_empty_string_matches_nothing():
    assert "error" in get_experience("   ")


def test_search_projects_fastapi_finds_regvault_and_regulatory_rag():
    names = {p["name"] for p in search_projects("fastapi")["projects"]}
    assert names == {"RegVault", "On-Premise Regulatory RAG"}


def test_search_projects_no_match_returns_zero():
    result = search_projects("cobol")
    assert result["count"] == 0
