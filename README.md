# Hi, I’m Santosh Teknur

**[Tech on Weekends](https://techonweekends.pages.dev/)** · Practical articles and code examples on AI, .NET and Azure.

**[TechBeyond Engineering Hub](https://github.com/santoshteknur/techbeyond-engineering-hub)** · Weekly AI-assisted engineering labs with source code and tests. [Workflow status](https://github.com/santoshteknur/techbeyond-engineering-hub/actions)

<p align="center">
  <img src="https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" alt="C#" />
  <img src="https://img.shields.io/badge/.NET-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" alt=".NET" />
  <img src="https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logoColor=white" alt="Azure" />
  <img src="https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white" alt="Angular" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</p>

<p align="center"><b>Reliable cloud applications · Agentic AI engineering · Architecture</b></p>

**C# · .NET · Azure · Angular · Python · Applied AI**

I build .NET APIs and Angular applications. My recent projects explore two questions. What happens when a service processes the same request twice? How should an AI workflow respond when it lacks evidence or needs a human decision?

[LinkedIn](https://www.linkedin.com/in/santosh-teknur-386783167/) · [All credentials](https://github.com/santoshteknur/Certificates#santosh-teknur--credentials) · [GitHub achievements](https://github.com/santoshteknur?tab=achievements)

## Certifications and badges

**[Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)](https://learn.microsoft.com/en-in/users/santoshteknur-1590/credentials/cf467f4f0cf744e2)** · Earned 20 December 2026

<p align="center">
  <a href="https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/DCCFB7CE33A7B395?sharingId=7DF263706EAD318E"><img width="86" alt="Azure Solutions Architect Expert" src="https://learn.microsoft.com/media/learn/certification/badges/microsoft-certified-expert-badge.svg" /></a>
  <a href="https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/BE7BFBD81C905B3E?sharingId=7DF263706EAD318E"><img width="86" alt="SQL AI Developer Associate" src="https://learn.microsoft.com/media/learn/certification/badges/microsoft-certified-associate-badge.svg" /></a>
  <a href="https://www.credly.com/badges/4e027a93-a7bc-450c-b7d2-9da530470cc9/linked_in_profile"><img width="86" alt="Python Essentials 1" src="https://images.credly.com/size/340x340/images/68c0b94d-f6ac-40b1-a0e0-921439eb092e/image.png" /></a>
</p>

<p align="center"><a href="https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/DCCFB7CE33A7B395?sharingId=7DF263706EAD318E">Azure Solutions Architect Expert</a> · <a href="https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/BE7BFBD81C905B3E?sharingId=7DF263706EAD318E">SQL AI Developer Associate</a> · <a href="https://www.credly.com/badges/4e027a93-a7bc-450c-b7d2-9da530470cc9/linked_in_profile">Python Essentials 1</a></p>

**Also earned in 2026** · [Azure AI Cloud Developer Associate](https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/716415D3AA8BD455?sharingId=7DF263706EAD318E) · [Fabric Analytics Engineer Associate](https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/1FF18570DEFD7FEC?sharingId=7DF263706EAD318E) · [Azure Administrator Associate](https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/465D66C331D20E46?sharingId=7DF263706EAD318E) · [Azure Developer Associate](https://learn.microsoft.com/api/credentials/share/en-in/santoshteknur-2834/F4E175A428E08C50?sharingId=7DF263706EAD318E)

[Browse all 15 credentials and course records](https://github.com/santoshteknur/Certificates#santosh-teknur--credentials)

## AI agent reliability

- [Token budgets in C#](https://github.com/santoshteknur/dotnet-agent-budget) · Try a three-call simulation to see when an agent should stop, even if its last call cost less than expected.
- [Tool traces in Python](https://github.com/santoshteknur/python-agent-trace-eval) · Audit a JSONL trace for skipped approvals, tool changes and duplicate executions.

Both examples run locally without an API key.

## [Checkout replay](https://github.com/santoshteknur/dotnet-checkout-replay)

[![Checkout API and Angular build](https://github.com/santoshteknur/dotnet-checkout-replay/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/santoshteknur/dotnet-checkout-replay/actions/workflows/verify.yml)

**What if a shopper clicks Pay twice?** The Angular client sends a request key to an ASP.NET Core API. Retry with the same amount to get the original simulated receipt. Change the amount and the API returns HTTP 409. The tests include 100 concurrent attempts against an in-memory ledger.

[C# API](https://github.com/santoshteknur/dotnet-checkout-replay/blob/main/Program.cs) · [Angular client](https://github.com/santoshteknur/dotnet-checkout-replay/blob/main/main.ts) · [Run locally](https://github.com/santoshteknur/dotnet-checkout-replay#run-locally)

## Azure and AI projects

**[Notification delivery](https://github.com/santoshteknur/azure-servicebus-notification-lab)** · [C# source](https://github.com/santoshteknur/azure-servicebus-notification-lab/blob/main/Program.cs) · [![Service Bus worker tests](https://github.com/santoshteknur/azure-servicebus-notification-lab/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/santoshteknur/azure-servicebus-notification-lab/actions/workflows/verify.yml)

Handle a lost acknowledgement with retries, a receipt lookup and an Azure Service Bus dead-letter queue.

**[RAG evaluation](https://github.com/santoshteknur/azure-rag-evaluation)** · [Python source](https://github.com/santoshteknur/azure-rag-evaluation/blob/main/evaluate.py) · [![RAG evaluation tests](https://github.com/santoshteknur/azure-rag-evaluation/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/santoshteknur/azure-rag-evaluation/actions/workflows/verify.yml)

Check citations, reject unsupported answers and retrieve policy text locally or through Azure AI Search.

**[Human review](https://github.com/santoshteknur/langgraph-review-lab)** · [Python source](https://github.com/santoshteknur/langgraph-review-lab/blob/main/review.py) · [![LangGraph tests](https://github.com/santoshteknur/langgraph-review-lab/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/santoshteknur/langgraph-review-lab/actions/workflows/verify.yml)

Pause LangGraph for a decision and prevent duplicate simulated refunds with SQLite.

**[MCP tool server](https://github.com/santoshteknur/mcp-csharp-tool-contracts)** · [C# source](https://github.com/santoshteknur/mcp-csharp-tool-contracts/blob/main/Program.cs) · [![MCP server tests](https://github.com/santoshteknur/mcp-csharp-tool-contracts/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/santoshteknur/mcp-csharp-tool-contracts/actions/workflows/verify.yml)

Check tool results for errors and empty text before a client displays them.

Each badge links to the latest GitHub Actions runs. Tests use synthetic data and run without live Azure services.

## Selected application projects

- [ASP.NET Core Web API](https://github.com/santoshteknur/Dotnet_Web_Api_Core_8) and [domain-driven design](https://github.com/santoshteknur/Domain-Driven-Design-) — C#, .NET 8 and Entity Framework Core study projects.
- [Gold receipt application](https://github.com/santoshteknur/Gold_Receipt-_WPF) — desktop development with C# and WPF.
- [Angular charts](https://github.com/santoshteknur/angular-charts) — hands-on frontend practice with Angular and TypeScript.

## From .NET to AI

I completed Wipro’s Forward Deployed Engineer learning journey, including hands-on labs and a capstone. I explored retrieval-augmented generation, LangChain, LangGraph, MCP and GitHub Actions. My next focus is evaluating AI workflows that combine tool calls, retrieved documents and human decisions.

**Backend and cloud** · C# · ASP.NET Core · Entity Framework Core · SQL · Redis · Azure · Microservices  
**Delivery** · Docker · Kubernetes · Azure DevOps · GitHub Actions  
**Frontend practice** · Angular · TypeScript · RxJS

[Badges](https://github.com/santoshteknur/Badge) · [All repositories](https://github.com/santoshteknur?tab=repositories)

**GitHub activity** · [2019](https://github.com/santoshteknur?tab=overview&from=2019-01-01&to=2019-12-31) · [2020](https://github.com/santoshteknur?tab=overview&from=2020-01-01&to=2020-12-31) · [2021](https://github.com/santoshteknur?tab=overview&from=2021-01-01&to=2021-12-31) · [2022](https://github.com/santoshteknur?tab=overview&from=2022-01-01&to=2022-12-31) · [2023](https://github.com/santoshteknur?tab=overview&from=2023-01-01&to=2023-12-31) · [2024](https://github.com/santoshteknur?tab=overview&from=2024-01-01&to=2024-12-31) · [2025](https://github.com/santoshteknur?tab=overview&from=2025-01-01&to=2025-12-31) · [2026](https://github.com/santoshteknur?tab=overview&from=2026-12-01&to=2026-12-31)

[Engineering references](https://github.com/santoshteknur/santoshteknur/blob/main/ENGINEERING-REFERENCES.md) · A reading guide to 96 external repositories covering .NET, Azure, Angular, Python and AI.
