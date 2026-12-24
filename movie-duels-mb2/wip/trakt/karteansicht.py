# karteansicht.py: walk.txt as a picture of letters, one letter = 48 units
W = set()
for l in open('walk.txt'):
    x, y = map(int, l.split()[:2]); W.add((x // 48, y // 48))
xs = [k[0] for k in W]
for y in range(max(k[1] for k in W), min(k[1] for k in W) - 1, -1): print('%6d ' % (y * 48) + ''.join('#' if (x, y) in W else '.' for x in range(min(xs), max(xs) + 1)))
