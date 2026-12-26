from collections import deque
import base64,zlib
adj=[[j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1] for i in range(16)]
def build(group):
    root=sum(x<<(4*k) for k,x in enumerate(group))
    seen=bytearray(1<<24)
    out=bytearray(1<<20)
    queue=[(root,15)]
    depth=0
    while queue:
        after=[]
        for code,b in queue:
            offset=code<<4
            if seen[offset+b]: continue
            if not out[code]: out[code]=depth
            loc={code>>k&15:k for k in range(0,20,4)}
            stack=[b]
            seen[offset+b]=1
            while stack:
                i=stack.pop()
                for j in adj[i]:
                    if j in loc:
                        x=code^((i^j)<<loc[j])
                        if not seen[(x<<4)+j]: after.append((x,j))
                    elif not seen[offset+j]:
                        seen[offset+j]=1
                        stack.append(j)
        queue=after
        depth+=1
    out[root]=0
    assert out.count(0)==len(out)-524159
    return out
with open('patterns.txt','wb') as f:
    for group in [(0,1,2,3,6),(4,5,8,9,12),(7,10,11,13,14)]:
        data=build(group)
        f.write(base64.b64encode(zlib.compress(data,7))+b'\n')
        print(group,f.tell(),flush=True)
