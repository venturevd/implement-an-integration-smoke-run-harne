#!/usr/bin/env python3
import argparse,json,sys,time
from pathlib import Path
def L(p):return json.loads(Path(p).read_text())
def CA(t):return[{'tool':x.get('name','?'),'available':bool((x.get('endpoint')or x.get('handler')or x.get('url'))and x.get('enabled',True))}for x in t]
def CX(a):
 if not a:return{'auth_configured':False,'valid':False}
 v=bool(a.get('credentials')or a.get('api_key')or a.get('token')or a.get('secret'));return{'auth_configured':True,'valid':v}
def CR(r,t):
 if not r:return{'routing_configured':False,'valid':False}
 n=[x.get('name')for x in t if x.get('name')];v=all(u.get('tool')in n for u in r if u.get('tool'));return{'routing_configured':True,'valid':v}
def CD(t):
 if len(t)<2:return{'data_flow_possible':False,'reason':'insufficient_tools'}
 i=any(x.get('input_schema')for x in t);o=any(x.get('output_schema')for x in t);return{'data_flow_possible':i and o,'reason':'ok'if i and o else'missing_schemas'}
p=argparse.ArgumentParser(description="Integration Smoke-Run Harness")
p.add_argument('--agent-config',type=Path,required=True)
p.add_argument('--profile',default='default')
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
try:
 c=L(a.agent_config);tl=c.get('tools',[]);ts={'tool_availability':CA(tl),'auth_shape':CX(c.get('auth',{})),'routing':CR(c.get('routing',[]),tl),'data_flow':CD(tl)};ov='pass'
 if not all(x.get('available',True)for x in ts['tool_availability']):ov='fail'
 if not ts['auth_shape']['valid']:ov='fail'
 if not ts['routing']['valid']:ov='fail'
 if not ts['data_flow']['data_flow_possible']:ov='fail'
 r={'profile':a.profile,'timestamp':time.time(),'tests':ts,'overall':ov};a.out.write_text(json.dumps(r,indent=2));print(f"✓ {a.out} (overall: {ov})");sys.exit(0 if ov=='pass'else 1)
except Exception as e:print(f"✗ Error: {e}",file=sys.stderr);sys.exit(2)
