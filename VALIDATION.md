# Validation record

Checked 2026-12-11 against the live MCP.vin public API using public sample VINs.

| Integration | Evidence | Remaining verification |
| --- | --- | --- |
| n8n manual demo | Imported and executed in official n8n 2.50.9 container; status success, both VIN items processed, final CSV binary 19,840 bytes; Chrome editor layout and manual UI execution passed, final binary panel shows downloadable 19.8 kB CSV | Google Sheets credentials/account path; Creator portal submission |
| Node-RED app | Imported and deployed in Node-RED 5.0.10 / Node.js 22.17.1; HTTP 200 real Honda report; Chrome visual review | Other screen sizes and deployment-specific authentication |
| Postman collection | Newman 6.2.1, five live HTTP 200 responses, 11 passing assertions; native Postman report HTTP 200 and Visualization checked in Chrome with Honda Accord, 22 combined MPG, recall caveat and full-report link | Other screen sizes |
| Open WebUI tool | Open WebUI 0.14.0 + local Qwen3 1.7B: native import/schema generation, model-selected function call and live execution through the saved-chat pipeline passed; native MCP.vin source citation verified; Community tool entry published | Answer wording varies by model |
| Windmill script | Full Windmill v1.907.0 server and Python worker: native script import, dependency lock and live job passed; script hash `9ee8dcb697bd3a6c`; Hub script published with inferred VIN schema | Other deployment configurations |

Automated regressions: eight Python and five JavaScript tests passed. They cover unknown-vs-zero semantics, retained provenance/match details, invalid input before network, async/error behavior, native source citations, n8n input limits and HTML escaping.

Runtime tests were local and isolated. No production MCP.vin application changes were required. Runtime logs and live response fixtures are excluded from source control. Availability in this repository does not imply acceptance by any third-party template library.

## Library publication

The [Node-RED flow](https://flows.nodered.org/flow/5457ae1e8567acb9806e9cce9559ad57) is live. Its library page was reviewed in Chrome and returned HTTP 200 without authentication. The [Postman workspace](https://www.postman.com/bpmatt-3803446/mcp-vin-vehicle-research-api/overview) contains the published five-request collection and setup documentation; its public workspace state and native visualization were verified in Chrome.

The [Open WebUI Community tool](https://openwebui.com/posts/7145aa60-93fc-43fa-831f-25fba4b61b59) and [Windmill Hub script](https://hub.windmill.dev/scripts/mcp.vin/23864/research-a-vehicle-by-vin-with-mcp.vin-mcp.vin) were published on December 11, 2026. Both pages show the code, setup instructions and MCP.vin links, return HTTP 200 without authentication, and embed code matching the tested source exactly. The n8n Creator submission remains pending account access.
