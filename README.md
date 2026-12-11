# MCP.vin integrations

Turn a VIN into a useful vehicle research tool in **n8n, Node-RED, Postman, Open WebUI or Windmill**. These examples use [MCP.vin](https://mcp.vin/)'s public HTTP API: no MCP.vin API key, paid connector or language model is needed for the lookups.

Start with the two-VIN n8n demo or the Node-RED browser app. Both have been executed in their native runtimes against the live service.

| App | What you get | Import and setup |
| --- | --- | --- |
| n8n | VIN list → specifications, EPA matches and recall scope → downloadable CSV | [n8n guide](n8n/README.md) |
| Node-RED | A browser form and styled vehicle report, built entirely with standard nodes | [Node-RED guide](node-red/README.md) |
| Postman | Five API examples, response checks and a vehicle-card visualizer | [Postman guide](postman/README.md) |
| Open WebUI | A native async tool an assistant can call to research one VIN | [Open WebUI guide](open-webui/README.md) |
| Windmill | A typed Python script with a VIN input and structured research output | [Windmill guide](windmill/README.md) |

Public example VIN: `1HGCM82633A004352` ([2003 Honda Accord report](https://mcp.vin/1HGCM82633A004352)). The n8n demo also includes `1N4AL11D75C109151`.

## Try a photo-to-price lookup in an MCP client

Connect your client to [the hosted MCP endpoint](https://mcp.vin/mcp). Use [this synthetic VIN-label photo](https://raw.githubusercontent.com/keptlive/vin-mcp/v2.1.0/tests/fixtures/accord-label.jpg) to try the two calls below.

1. Call `read_vin_image` with `image_base64` containing the JPEG bytes encoded as base64. The reader returns `1HGCM82633A004352` and asks you to compare it with the printed label.
2. Once you confirm the VIN, call `decode_vin` with `{"vin":"1HGCM82633A004352","sections":["specs","recalls","price"]}`.

On December 11, 2026, this returned a **2003 Honda Accord EX-V6**, **24 model-year recall campaigns**, and **45 dealer asking-price comparables**. The low, middle and high asking figures were **$4,000, $5,800 and $7,000**. Inventory and campaign counts change. Use the source date and sample size in your response, and check the manufacturer's lookup for the individual car's recall repair status.

The [open-source decoder](https://github.com/keptlive/vin-mcp/releases/tag/v2.1.0) can also read the image and decode the VIN on your machine. Its local database includes [26 documented NHTSA vPIC corrections](https://github.com/keptlive/vin-mcp/blob/main/docs/vpic-rule-fixes.md). The hosted price lookup uses MCP.vin's own dealer-listing index.

## What these tools report

- Decoded vehicle specifications and source provenance.
- EPA fuel economy for a matched configuration, including match details.
- Model-year recall campaigns, with an explicit distinction from the repair status of an individual VIN.
- Links to the full MCP.vin report and the appropriate recall-check destination.

Missing data remains unknown. A campaign count is **not** an open-repair count for this vehicle. These examples do not provide vehicle history or confirm that a recall repair was completed. EPA configuration figures are not measured consumption of a particular car.

## Request limits and data handling

VINs are sent to MCP.vin. Your workflow system, browser, exports or server logs may retain them. Use appropriate execution retention and access controls for your own deployment.

The report API currently allows 30 requests per minute per IP. The n8n and Node-RED examples pace requests three seconds apart; the Open WebUI tool paces calls within its tool instance. Separate instances, users and workflows share the server-side limit. Run the Postman collection with a 3000 ms delay. On HTTP 429, wait at least 60 seconds. These examples stop or return an error instead of silently treating a failed lookup as a successful report.

## Development and verification

The native imports are self-contained. Shared source lives in `scripts/`; regenerate after changing it:

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -p 'test_*.py'
node --test tests/formatters.test.mjs
```

[Validation record](VALIDATION.md) distinguishes native runtime tests from standalone Python tests and account-dependent steps. Library publication is separate from availability in this repository.

MIT licensed. [API documentation](https://mcp.vin/vin-decoder-api/) · [MCP server source](https://github.com/keptlive/vin-mcp) · [Report an integration issue](https://github.com/keptlive/mcp-vin-integrations/issues)
