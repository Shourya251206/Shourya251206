<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <img width="100%" src="light.svg" alt="Shourya Rathi — applied math and AI systems in Salt Lake City">
</picture>

<p><a href="https://shourya251206.github.io/Shourya251206/"><strong>Open the project lab ↗</strong></a> &nbsp; · &nbsp; <a href="https://shourya251206.github.io/Shourya251206/#systems">Replay a command log</a> &nbsp; · &nbsp; <a href="https://shourya251206.github.io/Shourya251206/#ridge">Try Git Ridge</a></p>

<p>I study computer science, applied mathematics and QAMO at the University of Utah. I build backend systems that keep working when parts of them fail: job queues that never lose or double-commit work, and tools that make AI agents show the evidence behind their answers. I’m especially interested in how to trace a bad answer back to the step that caused it.</p>

<table>
<tr><td width="50%" valign="top">

<strong><a href="https://github.com/Shourya251206/multi-agent-orchestrator">Multi-agent orchestrator ↗</a></strong>

<p>Four agent services coordinated through a Redis queue with atomic Lua transitions, leases and fencing tokens, tested against an 18-case crash and fault matrix.</p>

<code>Redis</code> <code>A2A</code> <code>MCP</code> <code>Docker</code>

</td><td width="50%" valign="top">

<strong><a href="https://github.com/Shourya251206/telemetry-mcp">Telemetry MCP ↗</a></strong>

<p>Six read-only MCP tools over metrics, logs and traces, with an evidence gate that names a failing dependency only when logs and traces agree.</p>

<code>MCP</code> <code>Observability</code> <code>pytest</code>

</td></tr>
<tr><td width="50%" valign="top">

<strong><a href="https://github.com/Shourya251206/AI_Agentic_RAG">Multi-agent search ↗</a></strong>

<p>Search across SharePoint documents and Fabric datasets from one Streamlit interface.</p>

<code>Azure ML</code> <code>Streamlit</code>

</td><td width="50%" valign="top">

<strong><a href="https://github.com/Shourya251206/code_converter_ollama">Local code translation ↗</a></strong>

<p>Upload a folder, preview translated files in the browser and download the result as a ZIP.</p>

<code>Ollama</code> <code>CodeLlama</code>

</td></tr></table>

<p><strong>Now building</strong> · <a href="https://github.com/Shourya251206/Shourya-s-portfolio">Aegis, TitanDB and Velocity</a>: a self-recovering Kubernetes operator for training jobs, a Raft-replicated key-value store and a streaming ranking pipeline. The Python reference models run today; the Go and Java systems are in progress. Also founding <strong>.Apply</strong>, a job search workspace in the University of Utah Software Incubator.</p>

<p><a href="ridge.py"><strong>Git Ridge</strong></a> · A tiny Python CLI that draws your last 30 days of commits in the terminal. Run <code>python3 ridge.py</code> inside a Git repository.</p>

<img alt="Commit activity across selected public projects" src="ridge.svg" width="100%">

<details>
<summary>How Git Ridge works</summary>

<img alt="Sample commit sequence" src="ridge.gif" width="100%">

```mermaid
flowchart LR
  A[Git history] --> B[Daily counts in UTC]
  B --> C[Longest streak]
  B --> D[Activity graph]
```

<p>Run <code>python3 ridge.py</code> in a checkout to count commits reachable from HEAD. The card above tracks my commits on the default branches of the search, OCR and two converter projects. It refreshes daily and excludes this profile’s automation.</p>

</details>

<p><a href="https://github.com/Shourya251206?tab=repositories">Explore all repositories →</a> &nbsp; · &nbsp; <a href="https://www.linkedin.com/in/shourya251206/">LinkedIn ↗</a></p>
