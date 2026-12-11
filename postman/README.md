# Vehicle Research Starter Kit for Postman

Open the [public Postman workspace](https://www.postman.com/bpmatt-3803446/mcp-vin-vehicle-research-api/overview) or [published collection](https://www.postman.com/bpmatt-3803446/mcp-vin-vehicle-research-api/collection/um9myxq/mcp-vin-vehicle-research-starter-kit).

Import [mcp-vin.postman_collection.json](https://raw.githubusercontent.com/keptlive/mcp-vin-integrations/main/postman/mcp-vin.postman_collection.json) into Postman.

The collection has five public GET examples: VIN validation, a full report, EPA fuel economy, model-year recall campaigns and VIN repair-check links. No authorization is required. Change the collection's `vin` variable to use your own VIN.

Send **Vehicle research report**, then open the response's **Visualize** tab for a compact vehicle card with a link back to [MCP.vin](https://mcp.vin/). Use a **3000 ms delay** in Collection Runner; avoid repeated rapid runs.

Command-line verification:

```sh
newman run postman/mcp-vin.postman_collection.json --delay-request 3000
```

Tested with Newman 6.2.1: five live requests and 11 assertions passed. On December 11, 2026, the native Postman report request returned HTTP 200 and its Visualization rendered the Honda Accord, EPA configuration, 22 combined MPG, recall-scope caveat and full-report link. VINs may remain in your Postman history.

[API documentation](https://mcp.vin/vin-decoder-api/) · [Source and other integrations](https://github.com/keptlive/mcp-vin-integrations)
