"""Curated study prompts. A link identifies the underlying reference, not authored article text."""
CATALOG = {
"Interview Prep": [
("What is the difference between an interface and an abstract class?", "An interface describes a contract; an abstract class can share state and implementation. In C#, try an IPaymentProcessor contract and an abstract processor with shared validation. When would composition be preferable?", "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/interfaces"),
("Why should a scoped service not be captured by a singleton?", "A singleton can outlive a request and retain a scoped dependency. Use a scope factory for background work. Follow-up: how would you dispose a scope after a failed job?", "https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection"),
("How do you handle simultaneous updates to a record?", "Use an optimistic concurrency token and handle conflicts explicitly. Try editing the same record from two contexts. Follow-up: when would an automatic retry lose a user's changes?", "https://learn.microsoft.com/en-us/ef/core/saving/concurrency"),
("Why should an async method accept a cancellation token?", "Pass the token through I/O to cancel work after a client disconnects. Distinguish a timeout from caller cancellation. Follow-up: which operations must still finish?", "https://learn.microsoft.com/en-us/dotnet/standard/threading/cancellation-in-managed-threads"),
],
"Learning": [
("Handle transient HTTP failures with resilience policies", "Learn retry and timeout configuration; simulate a 503 and verify the attempt budget. Avoid retrying writes without idempotency.", "https://learn.microsoft.com/en-us/dotnet/core/resilience/http-resilience"),
("Build a small Angular reactive form", "Create an email form with required and format validators. Inspect validation state before and after resetting the form.", "https://angular.dev/guide/forms/reactive-forms"),
("Understand managed identities", "Compare a managed identity with a client secret and sketch which principal needs access to a Key Vault.", "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview"),
("Learn structured logging in .NET", "Record an order ID as a named logging property. Compare searching structured properties with searching text.", "https://learn.microsoft.com/en-us/dotnet/core/extensions/logging"),
],
"C# Programs": [
("Count repeated characters in C#", "Try a Dictionary<char,int> loop, then GroupBy: var counts = text.GroupBy(c => c).ToDictionary(g => g.Key, g => g.Count()); Evaluate empty strings and case sensitivity. Both approaches take linear expected time.", "https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.groupby"),
("Find the first non-repeating character", "Count characters in a dictionary, then scan the original text in order. Alternative: group characters and select the first group with Count()==1. Test an empty string and a string containing only duplicates.", "https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.dictionary-2"),
("Reverse a sequence in C#", "Use a two-pointer swap on a char array or new string(input.Reverse().ToArray()). Test odd and even lengths. For user-visible Unicode characters, avoid reversing UTF-16 units blindly.", "https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.reverse"),
("Find intersections between two arrays", "Use a HashSet<int> for membership and a second set to suppress duplicates, or call left.Intersect(right). Compare empty inputs, duplicates and output ordering.", "https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.intersect"),
],
"Videos & Tutorials": [
("Watch C# fundamentals on the official .NET channel", "Choose a beginner topic and reproduce the sample in a console project. Review the published curriculum before selecting a lesson.", "https://www.youtube.com/@dotnet"),
("Azure architecture and platform videos", "Pick a video on an Azure service and reproduce the architecture diagram locally. Verify pricing before creating resources.", "https://www.youtube.com/@MicrosoftAzure"),
("Microsoft developer AI tutorials", "Select a Foundry or agent tutorial. Identify model deployment, identity and evaluation prerequisites.", "https://www.youtube.com/@MicrosoftDeveloper"),
("Angular official video tutorials", "Pick a current Angular tutorial and reproduce one component with the matching framework version.", "https://www.youtube.com/@Angular"),
],
"Career Roadmaps": [
("Backend .NET roadmap checkpoint", "Build an API, persistence and authorization flow; then add logging, reliability and deployment. Use the documentation as a checklist and practice each step in one project.", "https://learn.microsoft.com/en-us/aspnet/core/"),
("Azure developer roadmap checkpoint", "Review identity, compute, storage, messaging and monitoring. Design a low-cost deployment before creating cloud resources.", "https://learn.microsoft.com/en-us/azure/developer/"),
("AI engineer roadmap checkpoint", "Start with model APIs and evaluation; add retrieval, agents, security and monitoring after a small baseline works.", "https://learn.microsoft.com/en-us/azure/ai-foundry/"),
],
"Learning Resources": [
("Practice building an ASP.NET Core API", "Work through the tutorial and implement a second endpoint with validation and appropriate status codes.", "https://learn.microsoft.com/en-us/aspnet/core/tutorials/first-web-api"),
("Explore Angular components with hands-on guidance", "Create a component with a typed input and an output event; test the component with a parent.", "https://angular.dev/guide/components"),
("Learn Python with runnable examples", "Use the official tutorial to practice functions and exceptions; write a small input parser.", "https://docs.python.org/3/tutorial/"),
("Explore Azure Architecture Center guidance", "Pick a workload and identify its availability, security and observability requirements.", "https://learn.microsoft.com/en-us/azure/architecture/"),
],
"System Design": [
("Protect an overloaded downstream service", "Sketch a circuit breaker with closed, open and half-open states; simulate a slow dependency and measure failed calls.", "https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker"),
("Use a queue to absorb a traffic spike", "Draw a producer and background consumer; estimate backlog growth when incoming requests exceed processing capacity.", "https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling"),
("Keep read models separate from write models", "Sketch command and query paths. Decide how to handle delayed visibility after a write.", "https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs"),
],
"Free Alternatives": [
("Explore a local alternative to cloud photo storage", "Immich can organize a personal photo library. Self-hosting requires disk capacity, backups and maintenance.", "https://github.com/immich-app/immich"),
("Search source code locally", "ripgrep can search source trees from a terminal. Try filtering by file type and compare results with a plain recursive search.", "https://github.com/BurntSushi/ripgrep"),
("Synchronize files between your own devices", "Syncthing provides peer-to-peer synchronization. Verify versioning and backup settings before testing deletion.", "https://github.com/syncthing/syncthing"),
],
}
