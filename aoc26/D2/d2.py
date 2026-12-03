import sys, time
from datetime import date
sys.path.extend(['..', '.'])
from collections import *
from fetch import *
from util import *
from gridutil import *
import math
from collections import defaultdict as dd, Counter
from itertools import chain, combinations, permutations
#import drawgraph #only works in python3
#lo, hi, lt, pw = lazy_ints(multisplit(line, '-: ')) #chars only!
#or lo, hi, lt, pw = lazy_ints(multisplit(line, ['-',': ','))

#Run with command p3 setup.py 
# to setup everything
# then cd to day folder
#Run with command p3 d30.py p1 submit stat
# io = input only
# so = sample only

import re
#use regex re.split(' |,|: ', line)

def db(*a): 
    if DB: print(*a)

#crazy input, use multisplit? 
def parse(line):
    return lazy_ints(multisplit(line, ' ')) 
    

def p1(v):
    lines = v.strip().split('\n')
    chunks = tochunks(v)
    data = [parse(line) for line in lines][0]
    db(data)
    su = 0
    colors = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    curr = 0
    for c in data:
        pos = colors[c]
        dist = pos - curr if pos > curr else pos + len(colors) - curr
        #db('color', c, pos, 'curr', curr)
        curr = pos
        su += dist
    return su

def distance(start, end):
    colors = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    curr = colors[start]
    pos = colors[end]
    dist = pos - curr if pos > curr else pos + len(colors) - curr
    return dist

def p2(v):
    lines = v.strip().split('\n')
    chunks = tochunks(v)
    data = [parse(line) for line in lines][0]
    
    su = 0
    colors = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    cnt = Counter(list(data))
    used = set('r')

    curr = 'r'
    su = len(colors) * cnt[curr]
    reordered = [curr] * cnt[curr]
    db('start', su)
    while True:
        dist = Counter()
        for alt in colors.keys():
            if alt not in used and cnt[alt] > 0:
                dist[alt] = distance(curr, alt)
        if len(dist.most_common(1)) == 0: 
            db('reordered', ''.join(reordered))
            return su
        col, val = dist.most_common(1)[0]
        curr = col
        used.add(col)
        su += val
        su += len(colors) * (cnt[col] - 1)

        db('added', col, 'val', val, 'su', su)
        reordered += cnt[col] * [col] 

    return su


def manual():
    v = open("real.txt", 'r').read().strip('\n')
    print('part_1: {}\npart2: {}'.format(p1(v), p2(v)))
        
cmds, stats, io, so, DB = get_args(sys.argv)
if not io: run_samples(p1, p2, cmds)

if 'manual' in cmds: 
    manual()
    exit()

if not so: run(2026,2, p1, p2, cmds)
if stats: print_stats()

#manual()
