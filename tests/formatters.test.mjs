import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const root = new URL('../', import.meta.url);
const summary = readFileSync(new URL('scripts/summary.js', root), 'utf8');
const run = d => vm.runInNewContext(summary + ';summarize(d,"1HGCM82633A004352")', {d});
test('unknown coverage and absent mpg remain null',()=>{
  const r=run({valid:true,vehicle:{},recalls:{available:false,count:0},fuel_economy:{available:false,combined_mpg:0}});
  assert.equal(r.model_year_recall_campaigns,null);
  assert.equal(r.combined_mpg,null);
  assert.equal(r.vin_repair_status,'unknown');
});
test('available zero and source detail survive',()=>{
  const r=run({valid:true,vehicle:{},recalls:{available:true,count:0},fuel_economy:{available:true,match:'closest',combined_mpg:22,differences:['trim']}});
  assert.equal(r.model_year_recall_campaigns,0);
  assert.equal(JSON.parse(r.fuel_details).differences[0],'trim');
});
test('malformed report is rejected',()=>assert.throws(()=>run({valid:false}),/valid vehicle/));
test('n8n rejects oversized input and malformed VINs before HTTP',()=>{
  const w=JSON.parse(readFileSync(new URL('n8n/vin-research.json',root)));
  const code=w.nodes.find(n=>n.id==='prepare').parameters.jsCode;
  for(const input of [[{json:{vin:'BAD'}}],Array.from({length:11},()=>({json:{vin:'1HGCM82633A004352'}}))]) {
    assert.throws(()=>vm.runInNewContext(`(function(){${code}})()`,{$input:{all:()=>input}}));
  }
});
test('Node-RED renderer escapes untrusted fields and reports errors',()=>{
  const code=readFileSync(new URL('scripts/render.js',root),'utf8');
  const msg={vin:'<script>alert(1)</script>',problem:'<img src=x onerror=alert(1)>'};
  const out=vm.runInNewContext(`(function(){${code}})()`,{msg});
  assert.ok(!out.payload.includes('<script>alert'));
  assert.ok(!out.payload.includes('<img src=x'));
  assert.ok(out.payload.includes('&lt;img'));
  assert.equal(out.headers['Cache-Control'],'no-store');
});
