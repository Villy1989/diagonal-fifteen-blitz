import os
from zlib import decompress
from binascii import a2b_base64

groups=((0,1,2,3,6),(4,5,8,9,12),(7,10,11,13,14))
with open(os.path.join(os.path.dirname(__file__),'patterns.txt'),'rb') as src:
    tables=[decompress(a2b_base64(line)) for line in src]*2
transpose=[i%4*4+i//4 for i in range(16)]
moves=[[tuple(j for j in range(16) if j!=prev and
              abs(i//4-j//4)+abs(i%4-j%4)==1)
        for prev in range(17)] for i in range(16)]
info=[None]*16
for g,tiles in enumerate(groups):
    for k,t in enumerate(tiles):
        info[t+1]=(g,k*4)
updates=[]
for delta in range(16):
    updates.append([None]+[(g,delta<<k,h+3,transpose[delta]<<l)
        for t in range(15) for g,k in [info[t+1]]
        for h,l in [info[transpose[t]+1]]])

def solve(board):
    positions=[board.index(i+1) for i in range(15)]
    reflected=[transpose[positions[transpose[i]]] for i in range(15)]
    codes=[sum(p[t]<<(4*k) for k,t in enumerate(group))
           for p in (positions,reflected) for group in groups]
    a,b,c,d,e,f=[table[x] for table,x in zip(tables,codes)]
    normal=a+b+c
    mirror=d+e+f
    blank=board.index(0)
    def visit(i,prev,left,u,v):
        if left==0:
            return board==goal
        left-=1
        for j in moves[i][prev]:
            tile=board[j]
            g,x,h,y=updates[i^j][tile]
            old=codes[g]
            new=old^x
            tab=tables[g]
            r=u-tab[old]+tab[new]
            if r>left: continue
            other=codes[h]
            changed=other^y
            tab=tables[h]
            s=v-tab[other]+tab[changed]
            if s>left: continue
            codes[g]=new
            codes[h]=changed
            board[i]=tile
            board[j]=0
            if visit(j,i,left,r,s): return True
            board[j]=tile
            board[i]=0
            codes[g]=old
            codes[h]=other
        return False
    bound=max(normal,mirror)
    while not visit(blank,16,bound,normal,mirror):
        bound+=2
    return bound

goal=list(range(1,16))+[0]
def run(source,target):
    with open(source) as stream:
        values=list(map(int,stream.read().split()))
    with open(target,'w') as out:
        for i in range(0,len(values),16):
            print(solve(values[i:i+16]),file=out)

if __name__=='__main__':
    source=os.getenv('MAKEFUN_INPUT_DIR','/input')
    target=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
    name=os.listdir(source)[0]
    run(os.path.join(source,name),os.path.join(target,name[:-3]+'.out'))
