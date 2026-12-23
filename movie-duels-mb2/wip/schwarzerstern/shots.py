# shots.py TEMPLATE > FILE: "hide @x_blende" becomes the model numbers with that name
import sys
M = [l.split() for l in open('/home/user/work/run/base/modelle.txt')]
for l in open(sys.argv[1]):
    if '@' in l:
        a, n = l.split(None, 2)[:2]; r = l.split(None, 2)[2:] or ['']
        for m in M:
            if m[1].startswith(n[1:]): print(a, m[0], r[0].strip())
    else: print(l, end='')
