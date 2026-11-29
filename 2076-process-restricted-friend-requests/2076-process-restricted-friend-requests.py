class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression
                x = parent[x]
            return x

        result = []

        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:
                result.append(True)  # already same component
                continue

            ok = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False
                    break

            if ok:
                parent[ru] = rv
            result.append(ok)

        return result