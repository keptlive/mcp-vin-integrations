"""Print a small execution receipt from n8n's CLI log (no raw vehicle data)."""
import json
import sys

text = open(sys.argv[1]).read()
decoder = json.JSONDecoder()
for index, char in enumerate(text):
    if char != '{':
        continue
    try:
        result, _ = decoder.raw_decode(text[index:])
    except ValueError:
        continue
    if isinstance(result, dict) and result.get('status') == 'success' and 'data' in result:
        runs = result['data']['resultData']['runData']
        rows = runs['Prepare spreadsheet rows'][0]['data']['main'][0]
        binary = runs['Download vehicle CSV'][0]['data']['main'][0][0]['binary']['data']
        assert len(rows) == 2
        assert all(x['json']['vin_repair_status'] == 'unknown' for x in rows)
        assert {x['json']['vin'] for x in rows} == {'1HGCM82633A004352', '1N4AL11D75C109151'}
        assert binary['mimeType'] == 'text/csv' and binary['bytes'] > 0
        print(json.dumps({'status': result['status'], 'vehicles': [
            {k: x['json'][k] for k in ('vin', 'year', 'make', 'model')} for x in rows
        ], 'csv_file': binary['fileName'], 'csv_bytes': binary['bytes']}, indent=2))
        break
else:
    raise SystemExit('No successful n8n execution found')
