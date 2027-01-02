"""Publish upstream releases without contacting the portfolio website."""
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote

WATCH = {
    "dotnet/runtime": "Run C# services and background jobs",
    "dotnet/aspnetcore": "Build HTTP APIs and web apps",
    "dotnet/efcore": "Map C# objects to database tables",
    "microsoft/azure-pipelines-agent": "Run Azure Pipelines on your own machines",
    "Azure/azure-cli": "Automate Azure deployments",
    "Azure/bicep": "Describe Azure resources as code",
    "angular/angular": "Build TypeScript web apps",
    "microsoft/playwright": "Test browser workflows",
    "astral-sh/uv": "Manage Python environments and packages",
    "ollama/ollama": "Run language models locally",
    "open-webui/open-webui": "Chat with models in a browser",
    "run-llama/llama_index": "Connect documents to AI applications",
    "microsoft/semantic-kernel": "Integrate AI functions into applications",
    "BurntSushi/ripgrep": "Search large codebases from a terminal",
    "immich-app/immich": "Back up photos on your own server",
    "jellyfin/jellyfin": "Stream a personal media library",
    "syncthing/syncthing": "Synchronize folders between devices",
    "home-assistant/core": "Automate smart home devices",
}
FOUNDRY = {
    "microsoft/foundry-local": "Run Foundry models locally",
    "azure-ai-projects": "Connect Python apps to Microsoft Foundry projects",
    "azure-ai-evaluation": "Evaluate AI responses and retrieval quality",
    "azure-search-documents": "Index documents for Azure AI Search and RAG",
    "azure-identity": "Authenticate Azure workloads without embedded keys",
    "microsoft/agent-framework": "Build AI agents in .NET and Python",
    "Azure/azure-dev": "Deploy apps with the Azure Developer CLI",
    "Azure/azure-functions-core-tools": "Run Azure Functions locally",
    "Azure/azure-functions-dotnet-worker": "Build isolated .NET Azure Functions",
}
LLMS = {
    "openai/openai-dotnet": "Call OpenAI models from C#",
    "openai/openai-python": "Call OpenAI models from Python",
    "openai/openai-agents-python": "Build agent workflows and trace tool calls",
    "anthropics/anthropic-sdk-python": "Integrate Claude into Python apps",
    "googleapis/python-genai": "Use Gemini and Vertex AI from Python",
    "huggingface/transformers": "Load and fine-tune transformer models",
    "vllm-project/vllm": "Serve language models on GPUs",
    "langchain-ai/langgraph": "Build stateful agent workflows",
    "qdrant/qdrant": "Search embeddings for RAG",
    "modelcontextprotocol/csharp-sdk": "Connect C# apps to MCP tools",
}
CLOUD = {
    "kubernetes/kubernetes": "Orchestrate container workloads",
    "helm/helm": "Package Kubernetes deployments",
    "hashicorp/terraform": "Provision infrastructure across cloud providers",
    "aws/aws-cdk": "Define AWS infrastructure in code",
    "pulumi/pulumi": "Manage cloud resources in C# or Python",
}
GROUPS = {"Foundry and Azure AI": FOUNDRY, "LLMs and agents": LLMS,
          "Cloud infrastructure": CLOUD, "Other projects": WATCH.copy()}
WATCH.update(FOUNDRY | LLMS | CLOUD)
START, END = "<!-- upstream starts -->", "<!-- upstream ends -->"


def fetch(repo):
    try:
        if "/" not in repo:
            # A package feed isolates this SDK from unrelated Azure monorepo tags.
            with urlopen(f"https://pypi.org/pypi/{repo}/json", timeout=12) as res:
                package = json.load(res)
            versions = [(tuple(map(int, v.split("."))), v) for v, files in package["releases"].items()
                        if re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", v) and any(not f["yanked"] for f in files)]
            tag = max(versions)[1]
            stamp = min(f["upload_time_iso_8601"] for f in package["releases"][tag] if not f["yanked"])
            date = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            if date > datetime.now(timezone.utc):
                raise ValueError()
            return [date.strftime("%Y-%m-%dT%H:%M:%SZ"), tag]
        req = Request(f"https://api.github.com/repos/{repo}/releases/latest",
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                               "User-Agent": "Santosh-Release-Watch"})
        with urlopen(req, timeout=12) as res:
            item = json.load(res)
        stamp, tag = item["published_at"], item["tag_name"]
        if (item["prerelease"] or item["draft"] or
                not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9./+_-]{0,99}", tag) or
                ".." in tag or datetime.fromisoformat(stamp.replace("Z","+00:00")) > datetime.now(timezone.utc)):
            raise ValueError()
        return [stamp, tag]
    except (OSError, KeyError, ValueError, TypeError, AttributeError):
        print(f"::warning::No verified release for {repo}. Retaining any previous entry.")
        return None


def build(rows, page):
    ordered = sorted(rows, key=lambda name: (rows[name][0], name), reverse=True)
    lines = []
    for name in ordered:
        stamp, tag = rows[name]
        link = f"https://github.com/{name}/releases/tag/{quote(tag, safe='/.+-')}"
        if "/" not in name:
            link = f"https://pypi.org/project/{name}/{tag}/"
        lines.append(f"| [{name} {tag}]({link}) | {WATCH[name]} | {stamp[:10]} |")
    header = "| Project and release notes | Use it to | Published (UTC) |\n|---|---|---|\n"
    intro = "Stable releases from GitHub and PyPI, checked hourly."
    block = (START + "\n## Open-source releases I follow\n\n" + intro + "\n\n" + header +
             "\n".join(lines[:5]) + "\n\n[Foundry and Azure AI](UPSTREAM.md#foundry-and-azure-ai) · [LLMs and agents](UPSTREAM.md#llms-and-agents) · [Cloud](UPSTREAM.md#cloud-infrastructure) · [All projects](UPSTREAM.md)\n" + END)
    if START not in page and END not in page:
        page = page.rstrip() + "\n\n" + block + "\n"
    else:
        if page.count(START)!=1 or page.count(END)!=1 or page.index(START)>page.index(END):
            raise ValueError("Unexpected profile markers")
        page = page.split(START)[0] + block + page.split(END)[1]
    index = "# Open-source releases I follow\n\n" + intro + " If a source is unavailable, its last verified release stays visible.\n"
    for title, group in GROUPS.items():
        entries = [line for repo, line in zip(ordered, lines) if repo in group]
        index += f"\n## {title}\n\n" + header + "\n".join(entries) + "\n"
    return page, index


if __name__ == "__main__":
    cache = Path("upstream.json")
    old = json.loads(cache.read_text()) if cache.exists() else {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = dict(zip(WATCH, pool.map(fetch, WATCH)))
    count = sum(bool(v) for v in results.values())
    print(f"Verified {count} of {len(WATCH)} upstream releases")
    if not count:
        raise SystemExit("Upstream unavailable. Preserving existing files.")
    rows = {k:v or old.get(k) for k,v in results.items() if v or old.get(k)}
    path = Path("README.md")
    page, index = build(rows, path.read_text())
    assert build(rows, page) == (page, index)
    path.write_text(page)
    Path("UPSTREAM.md").write_text(index)
    cache.write_text(json.dumps(rows, sort_keys=True, indent=2)+"\n")
