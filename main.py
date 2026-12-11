import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        parent = [-1] * n
        need = n - 1
        cnt = 0
        ans = 0
        if m > 20 * n:
            from heapq import heapify, heappop

            packed = [(w << 17) | i for i, w in enumerate(ws)]
            heapify(packed)
            while packed and cnt < need:
                code = heappop(packed)
                i = code & 131071
                ru = us[i]
                while parent[ru] >= 0:
                    nxt = parent[ru]
                    if parent[nxt] >= 0:
                        parent[ru] = parent[nxt]
                    ru = nxt
                rv = vs[i]
                while parent[rv] >= 0:
                    nxt = parent[rv]
                    if parent[nxt] >= 0:
                        parent[rv] = parent[nxt]
                    rv = nxt
                if ru != rv:
                    if parent[ru] > parent[rv]:
                        ru, rv = rv, ru
                    parent[ru] += parent[rv]
                    parent[rv] = ru
                    ans += code >> 17
                    cnt += 1
        order = sorted(range(m), key=ws.__getitem__) if m <= 20 * n else ()
        for i in order:
            ru = us[i]
            while parent[ru] >= 0:
                nxt = parent[ru]
                if parent[nxt] >= 0:
                    parent[ru] = parent[nxt]
                ru = nxt
            rv = vs[i]
            while parent[rv] >= 0:
                nxt = parent[rv]
                if parent[nxt] >= 0:
                    parent[rv] = parent[nxt]
                rv = nxt
            if ru != rv:
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                ans += ws[i]
                cnt += 1
                if cnt == need:
                    break
        if cnt < need:
            ans = -1
    out = "/output/" + name[:-3] + ".out"
    with open(out, "w") as f:
        f.write(str(ans))


main()
