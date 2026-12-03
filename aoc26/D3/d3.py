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
    data = [parse(line) for line in lines]
    positions = set()
    rows = dd(list)
    grid = togrid(data)
    
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == '#':
                positions.add((r, c))
                rows[r].append(c)

    def getsides(i, pos, row):
        rest = row[i+1:]
        sides = []
        for n in rest:
            sides.append(n-pos)
        return sides


    su = 0
    for r in range(len(grid)):
        row = rows[r]
        for i, pos in enumerate(row):
            sides = getsides(i, pos, row)
            for sideL in sides:
                c3 = (r + sideL, pos)
                c4 = (r + sideL, pos + sideL)
                if c3 in positions and c4 in positions:
                    su += 1

    return su

def p2(v):
    lines = v.strip().split('\n')
    chunks = tochunks(v)
    data = [parse(line) for line in lines]
    positions = set()
    squares = set()

    grid = togrid(data)
    
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == '#':
                positions.add((r, c))
                

    def getdiff(p1, p2):
        r1, c1 = p1
        r2, c2 = p2
        return r2 -r1, c2 - c1


    su = 0
    points = sorted(list(positions))
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            dr, dc = getdiff(points[i], points[j])
            r, c = points[i]
            r2, c2 = points[j]
                        
            c3 = (r - dc, c + dr)
            c4 = (r2 - dc, c2 + dr)
            if c3 in positions and c4 in positions:
                li = sorted([points[i], points[j], c3, c4])
                lis = ','.join(map(str, li))
                squares.add(lis)
                
                db('added', lis, 'from ', dr, dc, 'points', points[i], points[j])
            
            #square 2
            c3 = (r + dc, c - dr)
            c4 = (r2 + dc, c2 - dr)
            if c3 in positions and c4 in positions:
                li = sorted([points[i], points[j], c3, c4])
                lis = ','.join(map(str, li))
                squares.add(lis)
                
                db('added', lis, 'from ', dr, dc, 'points', points[i], points[j])
        
    db(squares)
    return len(squares)


def manual():
    v = open("real.txt", 'r').read().strip('\n')
    print('part_1: {}\npart2: {}'.format(p1(v), p2(v)))
        
cmds, stats, io, so, DB = get_args(sys.argv)
if not io: run_samples(p1, p2, cmds)

if 'manual' in cmds: 
    manual()
    exit()

if not so: run(2026,3, p1, p2, cmds)
if stats: print_stats()

#manual()
