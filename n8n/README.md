# VINs to a vehicle research CSV

The manual template was submitted to n8n for human review on December 11, 2026 (submission 24851, “Generate vehicle research CSV from VINs with MCP.vin”). n8n estimates 3–5 business days; it is not yet a published library listing. The download below is available now.

Download [vin-research.json](https://raw.githubusercontent.com/keptlive/mcp-vin-integrations/main/n8n/vin-research.json), then use n8n's **Import from File** to create a workflow.

1. Open the imported workflow and execute it manually.
2. Open **Download vehicle CSV** and download its binary file.
3. Edit **Example VINs** to supply your own VINs. The input accepts `vin`, `VIN` or `VINs` text fields, one VIN per item or separated by commas/whitespace. Use 1–10 VINs per run.

The workflow validates input before sending requests, paces lookups, and exports one row per vehicle. The CSV includes vehicle specifications, EPA match details, model-year campaign count, source provenance and report links. JSON columns preserve source detail. Empty cells mean unknown.

No credentials or custom nodes are needed. Tested in n8n 2.50.9. An HTTP failure stops the run; wait at least 60 seconds after a rate-limit error. Avoid concurrent runs and do not schedule more than one run per minute.

## Google Sheets input

[google-sheets-vin-research.json](https://raw.githubusercontent.com/keptlive/mcp-vin-integrations/main/n8n/google-sheets-vin-research.json) replaces the sample-input node with Google Sheets **Get Row(s)**.

1. Import the workflow.
2. Open **Read your VIN sheet**, select your own Google credential, spreadsheet and sheet.
3. Use a sheet with a `vin` or `VIN` header and 1–10 populated rows.
4. Execute manually and download the CSV from the final node.

This variant reads the sheet and produces a separate CSV; it does not write back. The Google Sheets node requires account setup and has not been exercised with a connected Google account. The shared downstream workflow is runtime-tested.

VINs are sent to [MCP.vin](https://mcp.vin/). Model-year campaigns do not establish VIN-specific repair status; use the verification link. [API documentation](https://mcp.vin/vin-decoder-api/).
