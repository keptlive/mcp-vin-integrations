# Vehicle Research Starter Kit for Postman

Import [mcp-vin.postman_collection.json](https://raw.githubusercontent.com/keptlive/mcp-vin-integrations/main/postman/mcp-vin.postman_collection.json) into Postman.

The collection has five public GET examples: VIN validation, a full report, EPA fuel economy, model-year recall campaigns and VIN repair-check links. No authorization is required. Change the collection's `vin` variable to use your own VIN.

Send **Vehicle research report**, then open the response's **Visualize** tab for a compact vehicle card with a link back to [MCP.vin](https://mcp.vin/). Use a **3000 ms delay** in Collection Runner; avoid repeated rapid runs.

Command-line verification:

```sh
newman run postman/mcp-vin.postman_collection.json --delay-request 3000
```

Tested with Newman 6.2.1: five live requests and 11 assertions passed. The visualizer script executed successfully in Newman; its native Postman UI has not been visually reviewed. VINs may remain in your Postman history.

[API documentation](https://mcp.vin/vin-decoder-api/) · [Source and other integrations](https://github.com/keptlive/mcp-vin-integrations)
