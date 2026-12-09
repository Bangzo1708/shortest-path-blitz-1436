import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("SPB_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    if not nums:
        return
    n, m, q = nums[0], nums[1], nums[2]
    edge_end = 3 + 3 * m

    answers = [-1] * q
    if m:
        adj = [[] for _ in range(n)]
        for u, v, w in zip(nums[3:edge_end:3], nums[4:edge_end:3],
                           nums[5:edge_end:3]):
            adj[u].append((v, w))
        # Group queries by source; s == t is answered without a search.
        by_source = {}
        for idx, (s, t) in enumerate(zip(nums[edge_end::2],
                                         nums[edge_end + 1::2])):
            if s == t:
                answers[idx] = 0
            else:
                group = by_source.get(s)
                if group is None:
                    by_source[s] = [(t, idx)]
                else:
                    group.append((t, idx))

        dist = [INF] * n
        push = heappush
        pop = heappop
        inf = INF
        for source, group in by_source.items():
            targets = {t for t, _ in group}
            is_target = targets.__contains__
            remaining = len(targets)
            touched = [source]
            dist[source] = 0
            heap = [(0, source)]
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if is_target(u):
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    dv = dist[v]
                    if nd < dv:
                        if dv == inf:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, idx in group:
                d = dist[t]
                if d != inf:
                    answers[idx] = d
            for v in touched:
                dist[v] = inf
    else:
        for idx, (s, t) in enumerate(zip(nums[edge_end::2],
                                         nums[edge_end + 1::2])):
            if s == t:
                answers[idx] = 0

    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(map(str, answers)))
        if q:
            fh.write("\n")


if __name__ == "__main__":
    main()
