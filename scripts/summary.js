// Shared formatter embedded into the native n8n and Node-RED workflows.
function summarize(d, requestedVin) {
  const vin = d.vin || requestedVin;
  if (d.valid !== true || !d.vehicle || typeof d.vehicle !== 'object') {
    throw new Error('The service did not return a valid vehicle report.');
  }
  const v = d.vehicle, f = d.fuel_economy || {}, r = d.recalls || {};
  const knownRecalls = r.available === true;
  const fuelKnown = f.available === true;
  return {
    vin, year: v.year ?? null, make: v.make ?? null, model: v.model ?? null,
    trim: v.trim ?? null, body_class: v.body_class ?? null,
    engine_litres: d.engine?.displacement_l ?? null,
    fuel_type: d.engine?.fuel_type ?? null,
    transmission: d.transmission?.type ?? null,
    combined_mpg: fuelKnown ? (f.combined_mpg ?? null) : null,
    fuel_match: fuelKnown ? (f.match ?? null) : null,
    fuel_variant: fuelKnown ? (f.matched_variant ?? null) : null,
    fuel_summary: f.summary ?? null,
    fuel_source: f.data_source ?? null,
    fuel_source_url: f.source_url ?? null,
    fuel_details: JSON.stringify(f),
    model_year_recall_campaigns: knownRecalls ? (r.count ?? null) : null,
    recall_coverage: knownRecalls ? 'available' : 'unknown',
    recall_source: r.data_source ?? null,
    vin_repair_status: 'unknown',
    recall_scope: 'Model-year campaigns, not VIN-specific repair status. Check the manufacturer or NHTSA for this vehicle.',
    recall_check_url: d.recall_status?.verification_url ?? `https://www.nhtsa.gov/recalls?vin=${vin}`,
    decode_checks: JSON.stringify(d.decode_checks ?? null),
    provenance: JSON.stringify(d.provenance ?? null),
    assembled_at: d.provenance?.assembled_at ?? null,
    report_url: `https://mcp.vin/${vin}`,
    source: 'MCP.vin — NHTSA and EPA public data',
  };
}
