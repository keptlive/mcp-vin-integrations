# A VIN research app in Node-RED

**[Get this flow from the Node-RED library](https://flows.nodered.org/flow/5457ae1e8567acb9806e9cce9559ad57).**

Import [vehicle-research.json](https://raw.githubusercontent.com/keptlive/mcp-vin-integrations/main/node-red/vehicle-research.json) through **Menu → Import**, then deploy.

Open `/mcp-vin/report` on your Node-RED server, for example `http://localhost:1880/mcp-vin/report`. Enter `1HGCM82633A004352` and select **Research VIN**.

The page shows a vehicle card with specifications, EPA fuel economy and matching details, model-year campaigns, source provenance and a link to the full [MCP.vin](https://mcp.vin/) report. The flow uses only core nodes. No API key or extra npm nodes are needed.

The HTTP request runs on the Node-RED server. The input is validated, requests are paced at one per three seconds, output is HTML-escaped and unavailable data remains unknown. This adds a GET route to your server: use your usual HTTP access controls before exposing it publicly. VINs appear in the URL and may remain in browser/server logs.

Tested in Node-RED 5.0.10 with Node.js 22.17.1. The demo runtime settings in `scripts/node-red-settings.js` bind to localhost port 1886; they are only for local development. The import uses your existing Node-RED settings.

[API documentation](https://mcp.vin/vin-decoder-api/) · [Source and other integrations](https://github.com/keptlive/mcp-vin-integrations)
