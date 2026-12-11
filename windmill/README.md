# Research a vehicle by VIN in Windmill

Create a Python script in Windmill and paste [vehicle_report.py](vehicle_report.py). The typed `main(vin: str)` entrypoint supplies the input schema; use `1HGCM82633A004352` as the example VIN. Test and deploy the script in your workspace.

The adjacent `.script.yaml` contains metadata/schema for file-based workflows. No third-party Python package, resource credential or MCP.vin API key is required.

The result includes vehicle specifications, complete EPA match data, up to five model-year recall campaigns, source provenance and report/verification links. API failures raise an explicit error. Rate-limit schedules to stay below 30 requests per minute per outbound IP; wait at least 60 seconds after HTTP 429.

The Python `main` function has been run against the live API. Import and execution inside a full Windmill installation have not yet been tested. See [Windmill's Python script guide](https://www.windmill.dev/docs/getting_started/scripts_quickstart/python).

[MCP.vin](https://mcp.vin/) · [API documentation](https://mcp.vin/vin-decoder-api/) · [Source](https://github.com/keptlive/mcp-vin-integrations)
