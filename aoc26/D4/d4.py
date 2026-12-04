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

def okL(s, L):
    cnt = dd(set)
    for p in range(len(s)):
        modpos = p % L
        if s[p] != '?': 
            cnt[modpos].add(s[p])
            if len(cnt[modpos]) > 1: return False
    
    return True

def fix(s):
    for L in range(1, len(s) + 1):
        if okL(s, L):
            return L
    return len(s)
        

def p1(v):
    lines = v.strip().split('\n')
    chunks = tochunks(v)
    data = [parse(line) for line in lines]

    su = 0
    for i in range(len(data)):
        d = data[i]
        su += fix(d)

    return su

def p2(v):
    lines = v.strip().split('\n')
    chunks = tochunks(v)
    data = ''.join([str(parse(line)) for line in lines])
    db(len(data))
    su = 0
    su += fix(data)

    return su


def manual():
    v = open("real.txt", 'r').read().strip('\n')
    print('part_1: {}\npart2: {}'.format(p1(v), p2(v)))
        
cmds, stats, io, so, DB = get_args(sys.argv)
if not io: run_samples(p1, p2, cmds)

if 'manual' in cmds: 
    manual()
    exit()

if not so: run(2026,4, p1, p2, cmds)
if stats: print_stats()

#manual()
