import json
E=[]
def rect(i,x,y,w,h,label=None,bg="transparent",stroke="#1e1e1e",op=100,sw=2,fs=20,dashed=False):
    e={"type":"rectangle","id":i,"x":x,"y":y,"width":w,"height":h,"roundness":{"type":3},"strokeColor":stroke,"strokeWidth":sw}
    if bg!="transparent": e.update(backgroundColor=bg,fillStyle="solid")
    if op!=100: e["opacity"]=op
    if dashed: e["strokeStyle"]="dashed"
    if label: e["label"]={"text":label,"fontSize":fs}
    E.append(e)
def text(i,x,y,t,fs=22,color="#1e1e1e"):
    E.append({"type":"text","id":i,"x":x,"y":y,"text":t,"fontSize":fs,"strokeColor":color})
def arrow(i,x1,y1,x2,y2,label=None,both=False,color="#1e1e1e"):
    e={"type":"arrow","id":i,"x":x1,"y":y1,"width":x2-x1,"height":y2-y1,"points":[[0,0],[x2-x1,y2-y1]],"strokeColor":color,"strokeWidth":2,"endArrowhead":"arrow"}
    if both: e["startArrowhead"]="arrow"
    if label: e["label"]={"text":label,"fontSize":18}
    E.append(e)
E.append({"type":"cameraUpdate","width":1600,"height":1200,"x":0,"y":0})
# cluster
rect("cluster",260,20,1320,1160,bg="#f8f9fa",stroke="#868e96",op=60,dashed=True)
text("cl_t",280,28,"Kubernetes cluster",22,"#495057")
# kubectl outside
rect("kubectl",10,265,230,90,"kubectl\napply -f deployment.yaml",bg="#ffd8a8",stroke="#f59e0b",fs=18)
# control plane
rect("cp",290,60,1260,540,bg="#dbe4ff",stroke="#4a9eed",op=40)
text("cp_t",310,72,"Control plane",22,"#1e40af")
rect("etcd",330,150,200,80,"etcd",bg="#c3fae8",stroke="#22c55e")
rect("api",640,130,240,360,"API server",bg="#a5d8ff",stroke="#4a9eed",fs=24)
rect("sched",300,420,200,80,"Scheduler",bg="#d0bfff",stroke="#8b5cf6")
rect("cm",1020,90,500,370,bg="#e5dbff",stroke="#8b5cf6",op=50)
text("cm_t",1040,98,"Controller manager",22,"#6d28d9")
rect("depc",1050,150,440,90,"Deployment controller\ncreates ReplicaSet",bg="#fff3bf",stroke="#f59e0b")
rect("rsc",1050,300,440,90,"ReplicaSet controller\ncreates 2 Pod objects",bg="#fff3bf",stroke="#f59e0b")
arrow("a_kubectl",240,310,640,310,"submits Deployment",color="#c2410c")
arrow("a_etcd",640,190,530,190,"reads/writes state",both=True)
arrow("a_dep",1050,195,880,195,"watch, create",both=True)
arrow("a_rs",1050,345,880,345,"watch, create",both=True)
arrow("a_sched",500,460,640,460,"assigns node",both=True)
# workers
for n,wx in ((1,290),(2,940)):
    wy=680
    rect(f"w{n}",wx,wy,610,480,bg="#d3f9d8",stroke="#22c55e",op=40)
    text(f"w{n}_t",wx+20,wy+12,f"Worker node {n}",22,"#15803d")
    rect(f"kl{n}",wx+30,wy+60,200,80,"kubelet",bg="#a5d8ff",stroke="#4a9eed")
    rect(f"cr{n}",wx+380,wy+60,200,80,"Container runtime",bg="#ffd8a8",stroke="#f59e0b",fs=18)
    arrow(f"a_kr{n}",wx+230,wy+100,wx+380,wy+100,"asks to start")
    rect(f"pod{n}",wx+30,wy+230,550,200,bg="#ffffff",stroke="#1e1e1e",op=100)
    text(f"pod{n}_t",wx+50,wy+240,f"Pod web-{n}",22)
    rect(f"app{n}",wx+130,wy+300,420,90,"app container (web)",bg="#b2f2bb",stroke="#22c55e")
    arrow(f"a_run{n}",wx+480,wy+140,wx+480,wy+300,"runs")
# kubelets watch API
arrow("a_k1",445,740,700,490,"watch my Pods",both=True)
arrow("a_k2",1095,740,820,490,"watch my Pods",both=True)
json.dump({"elements":json.dumps(E,separators=(",",":"))},open("create_view.args.json","w"))
json.dump(E,open("elements.json","w"),indent=1)
print(len(E))
