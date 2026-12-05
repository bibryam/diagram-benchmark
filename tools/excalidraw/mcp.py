import sys,json,urllib.request
URL="https://mcp.excalidraw.com/mcp"
def call(method,params,id_):
    body=json.dumps({"jsonrpc":"2.0","id":id_,"method":method,"params":params}).encode()
    r=urllib.request.Request(URL,body,{"content-type":"application/json","accept":"application/json, text/event-stream"})
    t=urllib.request.urlopen(r,timeout=60).read().decode()
    line=[l for l in t.splitlines() if l.startswith("data:")][0][5:]
    return json.loads(line)
if __name__=="__main__":
    name=sys.argv[1]; args=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
    out=call("tools/call",{"name":name,"arguments":args},3)
    json.dump(out,open(sys.argv[3] if len(sys.argv)>3 else name+".out.json","w"),indent=1)
    print(json.dumps(out)[:200])
