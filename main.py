"""Shortest-path solver for the Shortest Path Blitz bounty.

Reads one case from MAKEFUN_INPUT_DIR/<id>.in and writes one answer per
query to MAKEFUN_OUTPUT_DIR/<id>.out.  One Dijkstra run per distinct query
source, stopping as soon as every target of that source is settled.
Standard library only, exact integer arithmetic throughout.
"""

import os
from heapq import heappush, heappop


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    case_id = in_name[:-3]

    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    pos = 3

    # Build the adjacency list: adj[u] is a list of (v, w) pairs.
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    # Group the queries by source; repeated (source, target) pairs share
    # one answer slot, and s == t is answered 0 without any search.
    answers = [-1] * q
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[qi] = 0
        else:
            bucket = by_source.get(s)
            if bucket is None:
                by_source[s] = [(t, qi)]
            else:
                bucket.append((t, qi))

    # One Dijkstra run per distinct source.  The distance and stamp arrays
    # are allocated once and reused across sources (a stamp marks which
    # entries belong to the current run), so a run costs nothing like O(N)
    # to set up even when there are hundreds of sources.  With no edges at
    # all, nothing is reachable except s == t, which is already answered,
    # so the searches are skipped outright.
    if m and by_source:
        dist = [0] * n
        stamp = [0] * n
        want_stamp = [0] * n
        want_slots = [None] * n
        run = 0
        heap_push = heappush
        heap_pop = heappop
        adj_local = adj
        dist_local = dist
        stamp_local = stamp
        want_stamp_local = want_stamp
        want_slots_local = want_slots

        for s, bucket in by_source.items():
            # Distinct targets of this source and the query slots asking
            # for each of them, recorded in stamped arrays so the hot
            # loop tests a target with one list index, not a dict lookup.
            run += 1
            remaining = 0
            for t, qi in bucket:
                if want_stamp_local[t] != run:
                    want_stamp_local[t] = run
                    want_slots_local[t] = [qi]
                    remaining += 1
                else:
                    want_slots_local[t].append(qi)
            dist_local[s] = 0
            stamp_local[s] = run
            heap = [(0, s)]
            while heap and remaining:
                d, u = heap_pop(heap)
                if stamp_local[u] != run or dist_local[u] != d:
                    continue
                if want_stamp_local[u] == run:
                    for qi in want_slots_local[u]:
                        answers[qi] = d
                    want_stamp_local[u] = 0
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj_local[u]:
                    nd = d + w
                    if stamp_local[v] != run or nd < dist_local[v]:
                        dist_local[v] = nd
                        stamp_local[v] = run
                        heap_push(heap, (nd, v))

    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(map(str, answers)))
        fh.write("\n")


if __name__ == "__main__":
    solve()
