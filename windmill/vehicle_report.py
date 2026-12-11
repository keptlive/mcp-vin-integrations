"""VIN research via MCP.vin. MIT. https://github.com/keptlive/mcp-vin-integrations"""
import json
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def _vin(value: str) -> str:
    value = value.strip().upper()
    if not re.fullmatch(r"[A-HJ-NPR-Z0-9]{17}", value):
        raise ValueError("Enter one 17-character VIN; I, O and Q are not valid VIN characters.")
    return value


def _fetch(vin: str) -> dict:
    # Fixed origin and validated path: never let a model choose an arbitrary URL.
    request = Request(f"https://mcp.vin/api/vin/{vin}", headers={
        "Accept": "application/json", "User-Agent": "MCPvin-Integrations/1.0"
    })
    try:
        with urlopen(request, timeout=45) as response:
            return json.load(response)
    except HTTPError as exc:
        if exc.code == 429:
            raise RuntimeError("MCP.vin rate limit reached. Wait at least 60 seconds before retrying.") from exc
        raise RuntimeError(f"MCP.vin returned HTTP {exc.code}. Try later or open the web report.") from exc
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("MCP.vin could not be reached within the request timeout.") from exc


def _summary(d: dict, vin: str) -> dict:
    if d.get("valid") is not True or not isinstance(d.get("vehicle"), dict):
        raise ValueError("The service did not return a valid vehicle report; check the VIN and checksum.")
    recalls = d.get("recalls") or {}
    campaigns = recalls.get("recalls") or []
    return {
        "vin": vin,
        "report_url": f"https://mcp.vin/{vin}",
        "vehicle": d["vehicle"],
        "engine": d.get("engine"),
        "transmission": d.get("transmission"),
        "fuel_economy": d.get("fuel_economy"),
        "recalls": {
            "scope": "model-year campaigns, not VIN-specific repair status",
            "available": recalls.get("available"),
            "count": recalls.get("count") if recalls.get("available") is True else None,
            "data_source": recalls.get("data_source"),
            "campaigns": [{k: c.get(k) for k in (
                "campaign_number", "component", "summary", "remedy", "report_received_date"
            )} for c in campaigns[:5]],
            "displayed_campaigns": min(5, len(campaigns)),
            "more_campaigns": len(campaigns) > 5,
        },
        "vin_repair_status": "unknown",
        "recall_check_url": (d.get("recall_status") or {}).get("verification_url"),
        "decode_checks": d.get("decode_checks"),
        "provenance": d.get("provenance"),
        "source_note": "MCP.vin public data. Unknown values are not zero. EPA values describe matching configurations, not measured consumption of this car. No vehicle history or repair-completion check is performed.",
    }


def main(vin: str = "1HGCM82633A004352") -> dict:
    """Return a compact report with source provenance and recall scope."""
    vin = _vin(vin)
    return _summary(_fetch(vin), vin)
