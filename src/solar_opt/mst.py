from .geometry import dist, relays_needed_for_edge

def mst_lex(facilities):
    edges = []
    n = len(facilities)

    for i in range(n):
        for j in range(i+1, n):
            d = dist(facilities[i], facilities[j])
            r = relays_needed_for_edge(d)
            edges.append((r, d, i, j))

    edges.sort()
    parent = list(range(n))

    def find(x):
        while parent[x]!=x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    mst = []
    for r,d,i,j in edges:
        ri,rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri
            mst.append((i,j,r,d))
            if len(mst)==n-1:
                break

    return mst
