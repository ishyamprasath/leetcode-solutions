
import json, glob, re, os
from typing import List
from collections import Counter
import itertools
M=json.load(open('/workspace/serve/dec12/meta.json'))
def conv(s):
    s=s.strip().rstrip('.')
    try: return json.loads(s.replace('true','true'))
    except Exception: return s
for f in sorted(glob.glob('/workspace/serve/dec12/[0-9]*.py')):
    n=os.path.basename(f).split('_')[0]; m=M.get(n)
    if not m: continue
    ns={'List':List,'Counter':Counter,'inf':float('inf')}; exec(open(f).read(),ns); obj=ns.get('Solution')
    if obj is None: continue
    obj=obj()
    meth=[a for a in dir(obj) if not a.startswith('_')][0]
    import inspect; k=len(inspect.signature(getattr(obj,meth)).parameters)
    lines=[l for l in m['ex'].split('\n') if l.strip()]
    outs=re.findall(r'Output:?\s*(.+)', m['content'])
    res=[]
    for t in range(len(lines)//k):
        args=[json.loads(x) for x in lines[t*k:(t+1)*k]]
        got=getattr(obj,meth)(*args)
        exp=conv(outs[t]) if t<len(outs) else None
        res.append(got==exp or json.dumps(got)==json.dumps(exp))
        if not res[-1]: print('  MISMATCH',n,args,got,repr(outs[t] if t<len(outs) else None))
    print(n, res)
