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

def initial_state(board):
    """Encode both orientations with the blank fixed at the goal corner under reflection."""
    positions = [0] * 16
    for cell, tile in enumerate(board):
        positions[tile - 1] = cell
    reflected = [transpose[positions[t]] for t in transpose]
    codes = []
    for orientation in (positions, reflected):
        for group in groups:
            packed = 0
            for tile in reversed(group):
                packed = (packed << 4) | orientation[tile]
            codes.append(packed)
    costs = [table[code] for table, code in zip(tables, codes)]
    return positions[-1], codes, sum(costs[:3]), sum(costs[3:])

def solve(values):
    board = values.copy()
    blank, codes, normal, mirror = initial_state(board)
    def visit(i, prev, left, u, v, edges=moves, shifts=updates, db=tables):
        # Zero total cost puts every numbered tile at its destination.
        if not u:
            return True
        remaining = left - 1
        for j in edges[i][prev]:
            tile = board[j]
            g, x, h, y = shifts[i ^ j][tile]
            old = codes[g]
            new = old ^ x
            direct = db[g]
            r = u + direct[new] - direct[old]
            if r > remaining:
                continue
            other = codes[h]
            changed = other ^ y
            diagonal = db[h]
            s = v + diagonal[changed] - diagonal[other]
            if s > remaining:
                continue
            codes[g] = new
            codes[h] = changed
            # The blank's slot is never read. Its index travels in the call.
            board[i] = tile
            if visit(j, i, remaining, r, s):
                return True
            board[j] = tile
            codes[g] = old
            codes[h] = other
        return False
    bound=max(normal,mirror)
    while not visit(blank,16,bound,normal,mirror):
        bound+=2
    return bound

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
