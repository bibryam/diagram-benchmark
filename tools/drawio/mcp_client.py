# Work folder: set DRAWIO_WORK (default tools/drawio/work, git-ignored). The original run used a temporary folder.
import os
WORK=os.environ.get("DRAWIO_WORK","tools/drawio/work")
import subprocess,json,sys
def run(calls,log):
    p=subprocess.Popen(["node",WORK+"/node_modules/@drawio/mcp/src/index.js"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    def s(m): p.stdin.write(json.dumps(m)+"\n"); p.stdin.flush()
    s({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"kiro","version":"1"}}});p.stdout.readline()
    s({"jsonrpc":"2.0","method":"notifications/initialized"})
    out=[]
    for i,(n,a) in enumerate(calls,10):
        s({"jsonrpc":"2.0","id":i,"method":"tools/call","params":{"name":n,"arguments":a}})
        r=json.loads(p.stdout.readline()); out.append(r)
    p.kill()
    json.dump([{"tool":n,"arguments":{k:(v if len(str(v))<300 else f"<{len(str(v))} chars>") for k,v in a.items()},"result":(json.dumps(r)[:600])} for (n,a),r in zip(calls,out)],open(log,"w"),indent=1)
    return out
if __name__=="__main__":
    r=run([("get_drawio_reference",{"format":"xml"})],WORK+"/ref-log.json")
    t=r[0]["result"]["content"][0]["text"]; open(WORK+"/ref.md","w").write(t); print(len(t))
