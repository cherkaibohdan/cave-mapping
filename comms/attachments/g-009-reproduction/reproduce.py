from pathlib import Path
import sys, json, warnings
import numpy as np
root=Path(__file__).parent
sys.path.insert(0,str(root/'src'))
from cavemap.register import umeyama,icp_polyline
from cavemap.survey_io import read_svx
from cavemap.export import survex
out={}
# Ordinary inverse fit is a useful positive control.
rng=np.random.default_rng(42)
truth=rng.normal(size=(6,3))
yaw=np.deg2rad(37)
R=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]])
s=1.03;t=np.array([5.,-2.,3.])
scan=s*(truth@R.T)+t
T=umeyama(scan,truth)
out['nondegenerate_inverse']={'rms':T.rms,'scale':T.s,'expected_scale':1/s,'rotation_max_error':float(np.max(np.abs(T.R-R.T)))}
# Controls on a straight passage do not determine roll around that passage.
a=np.array([[0.,0,0],[1,0,0],[2,0,0]])
roll=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
T=umeyama(a,a@roll.T)
check=np.array([[0.,1,0]])
out['collinear_controls']={'rms':T.rms,'held_out_error':float(np.linalg.norm(T.apply(check)-check@roll.T))}
with warnings.catch_warnings(record=True) as ws:
    warnings.simplefilter('always')
    T=umeyama(np.zeros((3,3)),np.ones((3,3)))
    out['repeated_controls']={'finite':bool(np.isfinite(T.apply(check)).all()),'warnings':[str(w.message) for w in ws]}
T=umeyama(truth,np.zeros_like(truth))
out['collapsed_destination']={'scale':T.s,'rms':T.rms}
try:
    T=icp_polyline(a,a)
    out['identity_icp']={'rms':T.rms}
except Exception as e:
    out['identity_icp']={'error':type(e).__name__+': '+str(e)}
cases={
'unit_reset':'*units tape feet\na b 10 0 0\n*units tape metres\nb c 10 0 0\n',
'angle_quantities':'*units compass grads\na b 10 100 45\n',
'scope_restore':'*begin\n*units tape feet\na b 10 0 0\n*end\nb c 10 0 0\n',
'equate':'a b 10 0 0\n*begin child\nx y 5 90 0\n*end child\n*equate b child.x\n',
'case':'*fix A 0 0 0\na b 10 0 0\n',
'declination':'*declination 90 degrees\na b 10 0 0\n',
}
for name,body in cases.items():
    p=root/(name+'.svx');p.write_text(body)
    coords,legs=read_svx(p)
    out[name]={'coords':{k:v.tolist() for k,v in coords.items()},'legs':legs}
# The exporter uses relative legs and synthetic numeric IDs, even for registered world coordinates.
p=root/'export_offset.svx'
survex(p,np.array([[100.,200.,30.],[110.,200.,30.]]),[],name='draft')
coords,legs=read_svx(p)
out['export_offset']={'coords':{k:v.tolist() for k,v in coords.items()},'text':p.read_text()}
(root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
