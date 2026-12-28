# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["cadquery==2.6.1"]
# ///
"""T05 only. Read STEP geometry, never execute submitted scripts."""
import math, sys, json
from pathlib import Path
import cadquery as cq

def plate(x=30, d=8, depth=None):
    return (cq.Workplane("XY").box(100,60,8,centered=(True,True,False))
            .faces(">Z").workplane().pushPoints([(-x,0),(x,0)]).hole(d,depth).val())

def check(path):
    obj=cq.importers.importStep(str(path)).val()
    if not obj.isValid() or len(obj.Solids())!=1:
        return {"通过":False,"错误":"需单一有效实体"}
    b=obj.BoundingBox()
    holes=[]
    for face in obj.Faces():
        if face.geomType()=="CYLINDER":
            c=face._geomAdaptor().Cylinder()
            p=c.Location()
            fb=face.BoundingBox()
            holes.append([p.X(),p.Y(),2*c.Radius(),fb.zmin,fb.zmax,abs(c.Axis().Direction().Z())])
    holes.sort()
    def near(a,b):
        return len(a)==len(b) and all(abs(x-y)<=0.0100001 for x,y in zip(a,b))
    ref=plate()
    delta=sum(s.Volume() for s in ref.cut(obj).Solids()+obj.cut(ref).Solids())
    dims=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
    tests={"外边界":near(dims,[-50,50,-30,30,0,8]),
           "两处完整圆柱面及孔位孔径深度":len(holes)==2 and all(near(h,[x,0,8,0,8,1]) for h,x in zip(holes,[-30,30])),
           "对称差体积达标":math.isfinite(delta) and abs(delta)<=0.1}
    return {"通过":all(tests.values()),"检查":tests,"边界":dims,"圆柱面_x_y_直径_z下_z上_轴Z绝对值":holes,"体积":obj.Volume(),"差异体积":delta}

if __name__=="__main__":
    files=sys.argv[1:]
    demo=not files
    if demo:
        folder=Path(__file__).parent/"样件"
        folder.mkdir(exist_ok=True)
        for name,part in [('01',plate()),('02',plate(x=28)),('03',plate(depth=6)),('04',plate(d=10))]:
            f=folder/(name+'.step')
            if not f.exists():
                cq.exporters.export(part,str(f))
            files.append(f)
    result=[]
    for f in files:
        try:
            r=check(f)
        except Exception as e:
            r={"通过":None,"需复核":str(e)}
        result.append({"文件":Path(f).name,**r})
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if demo:
        assert [r["通过"] for r in result]==[True,False,False,False]
