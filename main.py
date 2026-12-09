import os
from heapq import heappush, heappop

def main():
    name = next(n for n in os.listdir('/input') if n.endswith('.in'))
    inp = '/input/' + name
    out_path = '/output/' + name[:-3] + '.out'
    data = list(map(int, open(inp, 'rb').read().split()))
    N = data[0]; M = data[1]; Q = data[2]
    if M == 0:
        # No edges: a query answers 0 when s == t, else -1. Skip all
        # graph structures; this case is bounded by its 0.6 s cap.
        ans = ['0' if data[i] == data[i+1] else '-1' for i in range(3, 3 + 2*Q, 2)]
        open(out_path, 'w').write('\n'.join(ans) + '\n')
        return
    adj = [[] for _ in range(N)]
    idx = 3
    for _ in range(M):
        u = data[idx]; adj[u].append((data[idx+1], data[idx+2])); idx += 3
    ans = [0]*Q
    by_src = {}
    for qi in range(Q):
        sv = data[idx]; tv = data[idx+1]; idx += 2
        if sv == tv: ans[qi] = 0
        else: by_src.setdefault(sv, []).append((tv, qi))
    # Single dist array with an INF sentinel plus a touched list that is
    # reset after each source's run, instead of dist+stamp arrays: the
    # relaxation loop then needs one compare for the common non-improving
    # edge, and target detection reuses the tgt dict directly.
    INF = 1 << 62
    dist = [INF]*N
    for sv, qs in by_src.items():
        tgt = {}
        for tv, qi in qs:
            if tv in tgt: tgt[tv].append(qi)
            else: tgt[tv] = [qi]
        need = len(tgt)
        if not adj[sv]:
            for qlist in tgt.values():
                for qi in qlist: ans[qi] = -1
            continue
        di = dist
        di[sv] = 0
        touched = [sv]
        pq = [(0, sv)]
        found = 0
        push = heappush; pop = heappop
        while pq:
            d, u = pop(pq)
            if d != di[u]: continue
            if u in tgt:
                for qi in tgt[u]: ans[qi] = d
                found += 1
                if found == need: break
            for v, w in adj[u]:
                nd = d + w
                if nd < di[v]:
                    if di[v] == INF: touched.append(v)
                    di[v] = nd; push(pq, (nd, v))
        for tv, qlist in tgt.items():
            if di[tv] == INF:
                for qi in qlist: ans[qi] = -1
        for v in touched:
            di[v] = INF
    open(out_path, 'w').write('\n'.join(map(str, ans)) + '\n')

if __name__ == '__main__':
    main()
