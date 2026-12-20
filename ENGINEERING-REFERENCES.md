# Engineering references

A reading guide to 96 public repositories, from classic .NET to AI workflows. Each section starts with a design question. The links point to the original maintainers, who retain credit for their work. Check the project license before reusing code. Archived projects are included for historical context.

[Back to my projects](https://github.com/santoshteknur)

- [Classic .NET and desktop applications](#classic-net-and-desktop-applications)
- [SQL and data access](#sql-and-data-access)
- [ASP.NET and web APIs](#aspnet-and-web-apis)
- [Angular and TypeScript](#angular-and-typescript)
- [Modern .NET engineering](#modern-net-engineering)
- [Azure integration](#azure-integration)
- [Architecture and distributed systems](#architecture-and-distributed-systems)
- [Python and applied AI](#python-and-applied-ai)

## Classic .NET and desktop applications

How does a desktop application separate user input, business logic and service calls?

| Upstream repository | What to explore |
| --- | --- |
| [dotnet/vblang](https://github.com/dotnet/vblang) | Visual Basic language design and syntax decisions |
| [dotnet/roslyn](https://github.com/dotnet/roslyn) | C# and Visual Basic compiler services |
| [dotnet/winforms](https://github.com/dotnet/winforms) | Windows Forms events and controls |
| [dotnet/wpf](https://github.com/dotnet/wpf) | Data binding and dependency properties |
| [microsoft/WPF-Samples](https://github.com/microsoft/WPF-Samples) | Runnable examples of WPF layout and commands |
| [dotnet/samples](https://github.com/dotnet/samples) | Small examples of .NET APIs and language features |
| [dotnet/docs](https://github.com/dotnet/docs) | Tutorials and source examples for .NET |
| [dotnet/standard](https://github.com/dotnet/standard) | Historical .NET Standard API contracts • archived |
| [microsoft/referencesource](https://github.com/microsoft/referencesource) | Original .NET Framework implementations |
| [microsoft/dotnet-samples](https://github.com/microsoft/dotnet-samples) | Earlier .NET samples • archived |
| [dotnet/wcf](https://github.com/dotnet/wcf) | WCF client bindings and service contracts |
| [CoreWCF/CoreWCF](https://github.com/CoreWCF/CoreWCF) | Hosting existing WCF services on modern .NET |

## SQL and data access

Where should a database change be defined, tested and deployed?

| Upstream repository | What to explore |
| --- | --- |
| [microsoft/sql-server-samples](https://github.com/microsoft/sql-server-samples) | SQL Server sample databases and query patterns |
| [dotnet/ef6](https://github.com/dotnet/ef6) | Entity Framework 6 on existing applications |
| [dotnet/efcore](https://github.com/dotnet/efcore) | LINQ translation and change tracking |
| [DapperLib/Dapper](https://github.com/DapperLib/Dapper) | Mapping parameterized SQL results to C# objects |
| [fluentmigrator/fluentmigrator](https://github.com/fluentmigrator/fluentmigrator) | Versioned schema changes in C# |
| [microsoft/DacFx](https://github.com/microsoft/DacFx) | Schema comparison and database deployment |
| [microsoft/SqlScriptDOM](https://github.com/microsoft/SqlScriptDOM) | Parsing T-SQL into a syntax tree |
| [microsoft/mssql-docker](https://github.com/microsoft/mssql-docker) | SQL Server container examples |
| [microsoft/vscode-mssql](https://github.com/microsoft/vscode-mssql) | Working with SQL Server in VS Code |
| [microsoft/sqltoolsservice](https://github.com/microsoft/sqltoolsservice) | Services behind SQL editors |
| [microsoft/azuredatastudio](https://github.com/microsoft/azuredatastudio) | Historical database tooling • archived |
| [npgsql/npgsql](https://github.com/npgsql/npgsql) | Comparing ADO.NET access across database providers |

## ASP.NET and web APIs

How does an HTTP request reach an application service and return a validated response?

| Upstream repository | What to explore |
| --- | --- |
| [aspnet/AspNetWebStack](https://github.com/aspnet/AspNetWebStack) | Classic ASP.NET MVC and Web API request handling |
| [dotnet/aspnetcore](https://github.com/dotnet/aspnetcore) | Middleware, routing and dependency injection |
| [dotnet/AspNetCore.Docs](https://github.com/dotnet/AspNetCore.Docs) | Step-by-step web API examples |
| [dotnet-architecture/eShopOnWeb](https://github.com/dotnet-architecture/eShopOnWeb) | Layered web application example • archived |
| [dotnet/blazor-samples](https://github.com/dotnet/blazor-samples) | Component state and UI events in C# |
| [dotnet/razor](https://github.com/dotnet/razor) | Razor syntax and tooling |
| [OData/AspNetCoreOData](https://github.com/OData/AspNetCoreOData) | Exposing filterable data through HTTP |
| [domaindrivendev/Swashbuckle.AspNetCore](https://github.com/domaindrivendev/Swashbuckle.AspNetCore) | OpenAPI descriptions for controllers |
| [RicoSuter/NSwag](https://github.com/RicoSuter/NSwag) | Generating typed clients from API definitions |
| [FluentValidation/FluentValidation](https://github.com/FluentValidation/FluentValidation) | Reusable validation rules for request models |
| [dotnet/orleans](https://github.com/dotnet/orleans) | Virtual actors for stateful services |
| [dotnet/aspire](https://github.com/dotnet/aspire) | Starting and connecting local services |

## Angular and TypeScript

What changes when an Angular component moves from local state to shared asynchronous data?

| Upstream repository | What to explore |
| --- | --- |
| [microsoft/TypeScript](https://github.com/microsoft/TypeScript) | Type narrowing and compiler behavior |
| [angular/angular](https://github.com/angular/angular) | Components, templates and dependency injection |
| [angular/angular-cli](https://github.com/angular/angular-cli) | Build targets and workspace configuration |
| [angular/components](https://github.com/angular/components) | Material components and accessibility utilities |
| [ReactiveX/rxjs](https://github.com/ReactiveX/rxjs) | Observable streams, cancellation and operators |
| [ngrx/platform](https://github.com/ngrx/platform) | Store updates, selectors and effects |
| [angular-eslint/angular-eslint](https://github.com/angular-eslint/angular-eslint) | Lint rules for templates and TypeScript |
| [nrwl/nx](https://github.com/nrwl/nx) | Libraries and tasks across a shared workspace |
| [angular/angularfire](https://github.com/angular/angularfire) | Firebase integration in Angular |
| [primefaces/primeng](https://github.com/primefaces/primeng) | Data tables, filtering and form controls |
| [ng-bootstrap/ng-bootstrap](https://github.com/ng-bootstrap/ng-bootstrap) | Bootstrap components implemented for Angular |
| [analogjs/analog](https://github.com/analogjs/analog) | Angular routing and rendering conventions |

## Modern .NET engineering

How can you measure performance and test the behavior of a service when its dependencies fail?

| Upstream repository | What to explore |
| --- | --- |
| [dotnet/runtime](https://github.com/dotnet/runtime) | Garbage collection, tasks and base libraries |
| [dotnet/extensions](https://github.com/dotnet/extensions) | Configuration, dependency injection and hosting |
| [dotnet/BenchmarkDotNet](https://github.com/dotnet/BenchmarkDotNet) | Repeatable performance measurements |
| [dotnet/command-line-api](https://github.com/dotnet/command-line-api) | Parsing arguments for developer tools |
| [dotnet/sdk](https://github.com/dotnet/sdk) | How .NET projects build and publish |
| [dotnet/msbuild](https://github.com/dotnet/msbuild) | Targets, properties and build dependencies |
| [dotnet/diagnostics](https://github.com/dotnet/diagnostics) | Investigating traces, counters and dumps |
| [xunit/xunit](https://github.com/xunit/xunit) | Unit tests and data-driven test cases |
| [nunit/nunit](https://github.com/nunit/nunit) | Test fixtures and parameterized cases |
| [testcontainers/testcontainers-dotnet](https://github.com/testcontainers/testcontainers-dotnet) | Integration tests using disposable services |
| [serilog/serilog](https://github.com/serilog/serilog) | Structured logs with queryable properties |
| [App-vNext/Polly](https://github.com/App-vNext/Polly) | Bounded retries, timeouts and circuit breakers |

## Azure integration

Which parts of a cloud application can be tested locally before deploying resources?

| Upstream repository | What to explore |
| --- | --- |
| [Azure/azure-sdk-for-net](https://github.com/Azure/azure-sdk-for-net) | Azure client libraries and .NET examples |
| [Azure/azure-sdk-for-python](https://github.com/Azure/azure-sdk-for-python) | Python clients for search and cloud services |
| [Azure/azure-service-bus-emulator-installer](https://github.com/Azure/azure-service-bus-emulator-installer) | Local queue and topic experiments |
| [Azure/azure-functions-dotnet-worker](https://github.com/Azure/azure-functions-dotnet-worker) | C# function triggers in an isolated process |
| [Azure/azure-functions-durable-extension](https://github.com/Azure/azure-functions-durable-extension) | Durable orchestrations and activity retries |
| [Azure/azure-functions-host](https://github.com/Azure/azure-functions-host) | How the runtime dispatches triggered functions |
| [Azure/azure-functions-core-tools](https://github.com/Azure/azure-functions-core-tools) | Local function execution and debugging |
| [Azure/bicep](https://github.com/Azure/bicep) | Declarative Azure infrastructure |
| [Azure/azure-dev](https://github.com/Azure/azure-dev) | Application provisioning and deployment with azd |
| [Azure/azure-cli](https://github.com/Azure/azure-cli) | Resource management from the command line |
| [Azure/azure-cosmos-dotnet-v3](https://github.com/Azure/azure-cosmos-dotnet-v3) | Partition-aware access to Cosmos DB |
| [Azure-Samples/azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp) | Combining search and generation in a .NET application |

## Architecture and distributed systems

What belongs inside a service boundary, and how can a request be traced across services?

| Upstream repository | What to explore |
| --- | --- |
| [dotnet/eShop](https://github.com/dotnet/eShop) | Service interactions during checkout |
| [jasontaylordev/CleanArchitecture](https://github.com/jasontaylordev/CleanArchitecture) | Application use cases and dependency direction |
| [ardalis/CleanArchitecture](https://github.com/ardalis/CleanArchitecture) | Comparing domain and infrastructure boundaries |
| [kgrzybek/modular-monolith-with-ddd](https://github.com/kgrzybek/modular-monolith-with-ddd) | Module boundaries and domain events |
| [MassTransit/MassTransit](https://github.com/MassTransit/MassTransit) | Message consumers and saga state machines |
| [Particular/NServiceBus](https://github.com/Particular/NServiceBus) | Endpoint behavior and message recovery |
| [dapr/dapr](https://github.com/dapr/dapr) | Distributed application runtime components |
| [dapr/dotnet-sdk](https://github.com/dapr/dotnet-sdk) | Calling Dapr services from C# |
| [open-telemetry/opentelemetry-dotnet](https://github.com/open-telemetry/opentelemetry-dotnet) | Capturing traces, metrics and logs |
| [docker/awesome-compose](https://github.com/docker/awesome-compose) | Local multi-container application examples |
| [kubernetes/examples](https://github.com/kubernetes/examples) | Deployment and service manifests |
| [dotnet/dotnet-docker](https://github.com/dotnet/dotnet-docker) | Container image choices for .NET applications |

## Python and applied AI

How can an assistant retrieve evidence, use tools and pause for a person to review a decision?

| Upstream repository | What to explore |
| --- | --- |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | State transitions, checkpoints and interrupts |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | Connecting models to tools and retrieval |
| [langchain-ai/langchain-academy](https://github.com/langchain-ai/langchain-academy) | Hands-on graph exercises |
| [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) | Implementing MCP clients and servers in C# |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | Implementing MCP tools in Python |
| [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | Integrating model calls with application functions |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Agent orchestration in .NET and Python |
| [Azure-Samples/azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Retrieval and citations using Azure AI Search |
| [openai/openai-python](https://github.com/openai/openai-python) | Typed Python model requests and streaming |
| [openai/openai-dotnet](https://github.com/openai/openai-dotnet) | Model responses and tool calls in C# |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | Lessons on prompts, retrieval and evaluation |
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | Agent design patterns and practice exercises |
