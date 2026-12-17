import os, sys


def main():
    inp_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    inp = None
    if os.path.isdir(inp_dir):
        fs = os.listdir(inp_dir)
        if fs:
            inp = os.path.join(inp_dir, fs[0])
    if inp is None:
        inp = sys.argv[1]
    with open(inp, 'rb') as f:
        toks = f.read().split()
    pos = 0
    t = int(toks[pos]); pos += 1
    out = []
    for _ in range(t):
        n = int(toks[pos]); m = int(toks[pos + 1]); pos += 2
        adj = [0] * n
        seen = set()
        for _ in range(m):
            u = int(toks[pos]); v = int(toks[pos + 1]); pos += 2
            if u > v:
                u, v = v, u
            key = u * n + v
            if key in seen:
                continue
            seen.add(key)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve(n, adj)))
    res = '\n'.join(out) + '\n'
    if os.path.isdir(out_dir):
        name = os.path.basename(inp)
        if name.endswith('.in'):
            name = name[:-3] + '.out'
        p = os.path.join(out_dir, name)
    else:
        p = sys.argv[2]
    with open(p, 'w') as f:
        f.write(res)


def solve(n, adj):
    best = n

    def greedy_matching(live):
        used = 0
        cnt = 0
        m2 = live
        while m2:
            b = m2 & -m2
            i = b.bit_length() - 1
            m2 ^= b
            if used >> i & 1:
                continue
            nb = adj[i] & live & ~used
            if nb:
                jb = nb & -nb
                j = jb.bit_length() - 1
                used |= b | jb
                cnt += 1
        return cnt

    def rec(live, cover_size):
        nonlocal best
        while True:
            drop = 0
            m2 = live
            while m2:
                b = m2 & -m2
                i = b.bit_length() - 1
                m2 ^= b
                if (adj[i] & live) == 0:
                    drop |= b
            if not drop:
                break
            live &= ~drop
        lc = live.bit_count()
        total = cover_size + lc
        if total < best:
            best = total
        if cover_size + greedy_matching(live) >= best:
            return
        if live == 0:
            return
        pick = -1
        bd = -1
        m2 = live
        while m2:
            b = m2 & -m2
            i = b.bit_length() - 1
            m2 ^= b
            d = (adj[i] & live).bit_count()
            if d > bd:
                bd = d
                pick = i
        pb = 1 << pick
        nb = adj[pick] & live
        nbn = nb.bit_count()
        rec(live & ~pb & ~nb, cover_size + nbn)
        rec(live & ~pb, cover_size + 1)

    rec((1 << n) - 1, 0)
    return best


main()
