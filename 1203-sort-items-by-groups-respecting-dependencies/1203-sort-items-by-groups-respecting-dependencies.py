from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]
        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            queue = deque(i for i in range(len(indegree)) if indegree[i] == 0)
            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(indegree) else []

        item_order = topo_sort(item_graph, item_indegree)
        group_order = topo_sort(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        answer = []

        for g in group_order:
            answer.extend(grouped_items[g])

        return answer