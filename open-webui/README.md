# MCP.vin Vehicle Research for Open WebUI

Install from the [Open WebUI Community tool entry](https://openwebui.com/posts/7145aa60-93fc-43fa-831f-25fba4b61b59), published as version 1.0.1.

Copy [vehicle_research.py](vehicle_research.py) into a new tool in **Workspace → Tools** and save it. Enable the tool for a compatible model/chat using your Open WebUI tool controls.

Try: **“Research VIN 1HGCM82633A004352. Explain the EPA match and distinguish model-year recall campaigns from this car's repair status.”**

The async `research_vehicle` method validates the VIN and returns JSON containing specifications, full fuel-match detail, up to five recall campaign summaries, source provenance and a full-report link. It also attaches a native source citation to the MCP.vin report. Python's standard library is sufficient. No MCP.vin API key is required; the model and Open WebUI are supplied by your own installation.

HTTP requests run in a worker thread. Calls are paced within each tool instance; multiple instances still share the service's per-IP limit. Failed lookups return an error field. The tool sends only the supplied VIN to the fixed MCP.vin API origin.

Tested in Open WebUI 0.14.0 with a local Qwen3 1.7B model: native tool import, automatic function schema generation, model-driven tool selection, execution through the chat pipeline and a saved source citation all passed. The tool returned the live Honda report with 22 combined MPG and unknown VIN repair status. Answer wording still depends on the selected model. See [Open WebUI tool documentation](https://docs.openwebui.com/reference/plugins/tools/).

[MCP.vin](https://mcp.vin/) · [API documentation](https://mcp.vin/vin-decoder-api/) · [Source](https://github.com/keptlive/mcp-vin-integrations)
