import json
c=[]
def box(i,label,x,y,w,h,parent="1",style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;"):
    c.append(f'<mxCell id="{i}" value="{label}" style="{style}" vertex="1" parent="{parent}"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
def edge(i,label,s,t,extra="",both=False):
    arrows="startArrow=classic;" if both else ""
    c.append(f'<mxCell id="{i}" value="{label}" style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=classic;{arrows}fontSize=12;labelBackgroundColor=#ffffff;{extra}" edge="1" parent="1" source="{s}" target="{t}"><mxGeometry relative="1" as="geometry"/></mxCell>')
cont="rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;fontStyle=1;fontSize=15;arcSize=3;"
box("kubectl","kubectl&lt;br&gt;(developer machine)",30,330,130,70,style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fillColor=#f5f5f5;strokeColor=#666666;")
box("cluster","Kubernetes cluster",190,20,1290,910,style=cont+"dashed=1;fillColor=none;strokeColor=#666666;fontSize=18;")
box("cp","Control plane",30,50,1230,380,"cluster",cont+"fillColor=#dae8fc;strokeColor=#6c8ebf;")
box("cm","Controller manager",40,40,700,140,"cp",cont+"fillColor=#e1d5e7;strokeColor=#9673a6;")
box("dc","Deployment controller&lt;br&gt;&lt;i&gt;creates a ReplicaSet&lt;/i&gt;",20,50,320,70,"cm",style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fillColor=#ffffff;strokeColor=#9673a6;")
box("rc","ReplicaSet controller&lt;br&gt;&lt;i&gt;creates 2 Pod objects&lt;/i&gt;",360,50,320,70,"cm",style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fillColor=#ffffff;strokeColor=#9673a6;")
box("sched","Scheduler",800,60,260,80,"cp",style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fontStyle=1;fillColor=#fff2cc;strokeColor=#d6b656;")
box("api","API server",480,250,260,80,"cp",style="rounded=1;whiteSpace=wrap;html=1;fontSize=15;fontStyle=1;fillColor=#ffffff;strokeColor=#6c8ebf;strokeWidth=2;")
box("etcd","etcd",930,245,160,90,"cp",style="shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=12;fontSize=14;fontStyle=1;fillColor=#ffffff;strokeColor=#6c8ebf;")
for n,x in ((1,30),(2,660)):
    w=f"w{n}"
    box(w,f"Worker node {n}",x,480,600,400,"cluster",cont+"fillColor=#d5e8d4;strokeColor=#82b366;")
    box(f"kl{n}","kubelet",40,50,200,70,w,style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fontStyle=1;fillColor=#ffffff;strokeColor=#82b366;")
    box(f"cr{n}","Container runtime",340,50,220,70,w,style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fontStyle=1;fillColor=#ffffff;strokeColor=#82b366;")
    box(f"pod{n}",f"Pod (from the ReplicaSet)",30,200,540,170,w,cont+"fillColor=#ffffff;strokeColor=#d79b00;")
    box(f"app{n}","Application container",140,70,260,70,f"pod{n}",style="rounded=1;whiteSpace=wrap;html=1;fontSize=14;fillColor=#ffe6cc;strokeColor=#d79b00;")
edge("e1","submits Deployment","kubectl","api")
edge("e2","reads / writes state","api","etcd",both=True)
edge("e3","watches Deployments,&lt;br&gt;creates ReplicaSet","dc","api","exitX=0.5;exitY=1;entryX=0.1;entryY=0;")
edge("e4","watches ReplicaSets,&lt;br&gt;creates Pods","rc","api","exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
edge("e5","watches unassigned Pods,&lt;br&gt;records node","sched","api","exitX=0.5;exitY=1;entryX=0.9;entryY=0;")
for n,ex in ((1,0.2),(2,0.8)):
    edge(f"k{n}","watches Pods for its node",f"kl{n}","api",f"exitX=0.5;exitY=0;entryX={ex};entryY=1;")
    edge(f"r{n}","asks to start containers",f"kl{n}",f"cr{n}")
    edge(f"s{n}","starts",f"cr{n}",f"app{n}","exitX=0.5;exitY=1;entryX=0.8;entryY=0;")
xml='<mxGraphModel dx="1500" dy="1000" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1600" pageHeight="1000" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'+"".join(c)+'</root></mxGraphModel>'
open("diagram.xml","w").write(xml)
import sys; sys.path.insert(0,".")
from mcp import run
r=run([("create_drawio_file",{"path":"/tmp/drawio-work/source.drawio","content":xml})],"/tmp/drawio-work/mcp-calls.json")
print(json.dumps(r)[:500])
