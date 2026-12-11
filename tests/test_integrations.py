import asyncio
import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def module(path):
    spec = importlib.util.spec_from_file_location(path.replace('/', '_'), ROOT / path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


class DataScopeTests(unittest.TestCase):
    def setUp(self):
        self.w = module('windmill/vehicle_report.py')
        self.d = {'valid': True, 'vehicle': {'make': 'TEST'}, 'recalls': {'available': False, 'count': 0}, 'fuel_economy': {'available': False}}

    def test_missing_coverage_does_not_become_zero(self):
        r = self.w._summary(self.d, '1HGCM82633A004352')
        self.assertIsNone(r['recalls']['count'])
        self.assertEqual(r['vin_repair_status'], 'unknown')

    def test_explicit_zero_is_preserved(self):
        self.d['recalls']['available'] = True
        self.assertEqual(self.w._summary(self.d, '1HGCM82633A004352')['recalls']['count'], 0)

    def test_bad_vins_never_reach_network(self):
        for value in ['../../../etc/passwd', 'I' * 17, '', '1HGCM82633A004352/extra']:
            with self.subTest(value=value), patch.object(self.w, '_fetch') as fetch:
                with self.assertRaises(ValueError):
                    self.w.main(value)
                fetch.assert_not_called()

    def test_invalid_decode_is_an_error(self):
        with self.assertRaises(ValueError):
            self.w._summary({'valid': False}, '1HGCM82633A004352')

    def test_scope_provenance_and_fuel_match_are_kept(self):
        self.d['provenance'] = {'assembled_at': 'test-date'}
        self.d['fuel_economy'] = {'available': True, 'match': 'closest', 'differences': ['different transmission']}
        r = self.w._summary(self.d, '1HGCM82633A004352')
        self.assertEqual(r['fuel_economy'], self.d['fuel_economy'])
        self.assertEqual(r['provenance'], self.d['provenance'])

    def test_webui_errors_remain_errors(self):
        tool = module('open-webui/vehicle_research.py').Tools()
        self.assertIn('error', json.loads(asyncio.run(tool.research_vehicle('bad'))))

    def test_webui_async_real_entrypoint_with_fixture(self):
        m = module('open-webui/vehicle_research.py')
        with patch.object(m, '_fetch', return_value=self.d):
            result = json.loads(asyncio.run(m.Tools().research_vehicle('1hgcm82633a004352')))
        self.assertEqual(result['vin'], '1HGCM82633A004352')
        self.assertIsNone(result['recalls']['count'])

    def test_webui_attaches_full_report_source(self):
        m = module('open-webui/vehicle_research.py')
        events = []
        async def emit(event):
            events.append(event)
        with patch.object(m, '_fetch', return_value=self.d):
            result = json.loads(asyncio.run(m.Tools().research_vehicle('1HGCM82633A004352', emit)))
        self.assertEqual(events[0]['type'], 'source')
        self.assertEqual(events[0]['data']['metadata'][0]['url'], result['report_url'])
        citation = json.loads(events[0]['data']['document'][0])
        self.assertEqual(citation['vin_repair_status'], 'unknown')
        self.assertIsNone(citation['model_year_recall_campaigns'])


if __name__ == '__main__':
    unittest.main()
