"""Structured CV data.

Source of truth for the human-readable CV: cv/empresa/AI_Engineer_Fullstack_Content.md.
tests/test_server.py fails if a company or project listed here disappears from that file,
so the two cannot drift silently.
"""

from dataclasses import dataclass, field

CV_SOURCE = "cv/empresa/AI_Engineer_Fullstack_Content.md"


@dataclass(frozen=True)
class Experience:
    company: str
    role: str
    start: str
    end: str
    bullets: tuple[str, ...] = ()
    tech: tuple[str, ...] = ()
    client: str | None = None


@dataclass(frozen=True)
class Project:
    name: str
    url: str
    summary: str
    tech: tuple[str, ...] = field(default=())


PROFILE = {
    "name": "Marcos Raimundo Lozina",
    "title": "AI Engineer | Fullstack Developer",
    "location": "Buenos Aires, Argentina (remote, GMT-3)",
    "summary": (
        "Senior engineer with 12+ years building production systems end to end, "
        "now focused on AI engineering: RAG pipelines, agentic workflows and "
        "LLM-powered products on real business data. Measures quality instead of "
        "assuming it (13/13 out-of-corpus trap questions abstained in a public RAG eval) "
        "and builds AI that cites its sources and abstains when it should."
    ),
    "links": {
        "linkedin": "https://linkedin.com/in/marcos-raimundo-lozina",
        "github": "https://github.com/marcoslozina",
        "website": "https://marcoslozina.com",
    },
    "languages": {"Spanish": "Native", "English": "B2", "Portuguese": "B2"},
    "certifications": [
        "AWS Certified Cloud Practitioner (2024)",
        "Anthropic AI Fluency (2026)",
        "Anthropic Claude 101 (2026)",
    ],
}

EXPERIENCE: tuple[Experience, ...] = (
    Experience(
        company="Svitla Systems",
        role="Senior Software Engineer | Agentic AI & Python",
        start="2026-11",
        end="present",
        bullets=(
            "Building agentic development workflows in Python, with AI coding agents "
            "(Claude Code) generating client features.",
            "Designing the agent flows that produce the code, and reviewing and validating "
            "everything they generate.",
        ),
    ),
    Experience(
        company="Globant",
        client="LATAM Airlines",
        role="Senior Fullstack Developer & AI Engineer",
        start="2024-01",
        end="2026-11",
        bullets=(
            "Built the RAG/LLM retrieval layer in Python (LangChain, LangGraph, Vertex AI) "
            "feeding the airline's Java/Spring Boot core: document lookup cut from 20+ min "
            "to sub-second across 300+ docs; patterns adopted by LATAM teams.",
            "Built multi-step LLM automation pipelines in Python (Celery, n8n) deployed on "
            "GKE with the Gemini API.",
            "Alongside the AI work: led the Java 17 migration of core services and built "
            "React + TypeScript front-ends.",
        ),
        tech=(
            "Python", "LangChain", "LangGraph", "RAG", "LLM", "Vertex AI", "Gemini API",
            "Celery", "n8n", "Java", "Spring Boot", "React", "TypeScript", "GCP (GKE)",
            "Docker", "Kubernetes", "PostgreSQL", "Redis",
        ),
    ),
    Experience(
        company="Tenpo",
        role="Senior Fullstack Developer",
        start="2022-02",
        end="2023-12",
        bullets=(
            "Architected a real-time inbox platform on Apache Kafka (+20% MAU), "
            "with a React + TypeScript UI over Spring Boot microservices.",
            "Shipped one of the company's first production LLM automations in Python "
            "(OpenAI API) for financial text classification.",
            "Delivered cloud-native microservices on AWS and Azure with zero-downtime deploys.",
        ),
        tech=(
            "Java", "Spring Boot", "Python", "OpenAI API", "LLM", "React", "TypeScript",
            "Apache Kafka", "RabbitMQ", "AWS", "Azure", "PostgreSQL", "MongoDB", "Redis",
            "Docker", "Kubernetes",
        ),
    ),
    Experience(
        company="Globant",
        client="Equifax",
        role="Senior Fullstack Developer",
        start="2020-06",
        end="2022-01",
        bullets=(
            "Built Java/Spring Boot services and Angular + TypeScript front-ends on GCP, "
            "serving millions of consumers.",
            "Remediated critical OWASP Top 10 vulnerabilities across financial data pipelines; "
            "CI/CD with Jenkins and SonarQube.",
        ),
        tech=(
            "Java", "Spring Boot", "Angular", "TypeScript", "GCP (GKE, Cloud SQL, Firestore)",
            "PostgreSQL", "Docker", "Kubernetes", "Jenkins", "SonarQube",
        ),
    ),
    Experience(
        company="CDT Soluciones",
        client="OSDE",
        role="Fullstack Developer & Solution Architect",
        start="2017-07",
        end="2020-05",
        bullets=(
            "Led one of Argentina's first enterprise-scale conversational AI deployments "
            "(Google Cloud AI + NLP) for a 3M+ member health insurer, automating ~30% of "
            "tier-1 support.",
            "Architected the multi-tenant GCP infrastructure and the Java/Spring Boot + "
            "Angular application.",
        ),
        tech=(
            "Java", "Spring Boot", "Angular", "TypeScript", "NLP", "Google Cloud AI",
            "GCP (GKE, App Engine, Cloud SQL, Firestore)", "Docker", "Kubernetes",
        ),
    ),
    Experience(
        company="Softplan",
        role="Fullstack Java Developer",
        start="2014-02",
        end="2017-06",
        bullets=(
            "Built mission-critical legal-tech systems for 50+ government agencies in Brazil: "
            "document processing and court-workflow automation.",
        ),
        tech=("Java", "Spring", "Java EE", "Struts", "Hibernate", "PostgreSQL"),
    ),
)

PROJECTS: tuple[Project, ...] = (
    Project(
        name="RegVault",
        url="https://regvault-staging.web.app",
        summary=(
            "Contract-risk SaaS scoring contracts against 11 regulatory frameworks "
            "with page-level citations; live on GCP."
        ),
        tech=("Python", "FastAPI", "Vertex AI", "React"),
    ),
    Project(
        name="mcp-audit",
        url="https://github.com/marcoslozina/mcp-audit",
        summary=(
            "Open-source security scanner for MCP servers: hidden-Unicode prompt injection, "
            "tool poisoning, secrets."
        ),
        tech=("Python", "pytest", "GitHub Actions", "MCP"),
    ),
    Project(
        name="migrate-guard",
        url="https://github.com/marcoslozina/migrate-guard",
        summary=(
            "Open-source parity testing for AI-assisted rewrites, on PyPI: diffs legacy vs. "
            "rewrite responses and DB state."
        ),
        tech=("Python", "pytest"),
    ),
    Project(
        name="On-Premise Regulatory RAG",
        url="https://github.com/marcoslozina/regulatory-rag-onprem",
        summary=(
            "Cites its sources or abstains: two agents, rule-based supervisor, "
            "OpenTelemetry, real-model evals in CI."
        ),
        tech=(
            "Python", "FastAPI", "LangGraph", "Ollama", "pgvector", "OpenTelemetry", "RAG",
        ),
    ),
    Project(
        name="cv-mcp",
        url="https://github.com/marcoslozina/cv-mcp",
        summary="This CV as an MCP server with cited answers.",
        tech=("Python", "MCP", "pytest"),
    ),
)
