from .geometry import dist

def relocate(facilities, demands, assignment, neighbors, step=0.5):
    newF = facilities[:]
    for i,f in enumerate(facilities):
        if not assignment.get(i):
            continue

        # compute neighbor centroid
        if not neighbors.get(i):
            continue
        tx = sum(facilities[j][0] for j in neighbors[i]) / len(neighbors[i])
        ty = sum(facilities[j][1] for j in neighbors[i]) / len(neighbors[i])
        target = (tx,ty)

        nx = f[0] + step*(target[0]-f[0])
        ny = f[1] + step*(target[1]-f[1])

        if all(dist((nx,ny), demands[d]) <= 20.0 for d in assignment[i]):
            newF[i] = (nx,ny)

    return newF
