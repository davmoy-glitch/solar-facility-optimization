import math

R_COVER = 20.0
L_SEG = 50.0

def dist(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def relays_needed_for_edge(d):
    if d <= 1e-12:
        return 0
    return max(0, math.ceil(d / L_SEG) - 1)

def place_relays_on_segment(a, b, n):
    if n <= 0:
        return []
    k = n + 1
    return [
        (a[0] + (i/k)*(b[0]-a[0]), a[1] + (i/k)*(b[1]-a[1]))
        for i in range(1, k)
    ]

def circle_intersections(c1, c2, r=R_COVER):
    x0,y0 = c1
    x1,y1 = c2
    d = dist(c1, c2)
    if d == 0 or d > 2*r:
        return []
    a = d / 2
    h = math.sqrt(max(0, r*r - a*a))
    xm = x0 + a*(x1-x0)/d
    ym = y0 + a*(y1-y0)/d
    rx = -(y1-y0)/d
    ry = (x1-x0)/d
    return [
        (xm + h*rx, ym + h*ry),
        (xm - h*rx, ym - h*ry)
    ]
