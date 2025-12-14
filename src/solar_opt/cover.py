from .geometry import dist, R_COVER

def greedy_cover(demands, candidates, covers):
    uncovered = set(range(len(demands)))
    chosen = []

    while uncovered:
        best = None
        best_gain = -1
        for i, cov in enumerate(covers):
            gain = len([d for d in cov if d in uncovered])
            if gain > best_gain:
                best_gain = gain
                best = i
        if best is None or best_gain == 0:
            break
        chosen.append(candidates[best])
        for d in covers[best]:
            uncovered.discard(d)

    return chosen

def prune_redundant(demands, facilities):
    covers = [[i for i,d in enumerate(demands) if dist(f,d)<=R_COVER]
              for f in facilities]

    counts = [0]*len(demands)
    for c in covers:
        for d in c:
            counts[d]+=1

    i = 0
    while i < len(facilities):
        if all(counts[d] > 1 for d in covers[i]):
            for d in covers[i]:
                counts[d]-=1
            facilities.pop(i)
            covers.pop(i)
        else:
            i += 1

    return facilities

def exact_set_cover(masks, fullmask):
    best = len(masks)
    def dfs(i, mask, used):
        nonlocal best
        if used >= best:
            return
        if mask == fullmask:
            best = used
            return
        if i >= len(masks):
            return
        dfs(i+1, mask|masks[i], used+1)
        dfs(i+1, mask, used)
    dfs(0, 0, 0)
    return best
