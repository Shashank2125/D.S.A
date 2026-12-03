
from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs and indegree arrays
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Step 3: Build dependencies
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Step 4: Topological sort for groups
        group_order = self.topoSort(
            group_graph, group_indegree
        )

        if not group_order:
            return []

        # Step 5: Topological sort for items
        item_order = self.topoSort(
            item_graph, item_indegree
        )

        if not item_order:
            return []

        # Step 6: Collect items by group
        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Step 7: Combine items in group order
        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result

    def topoSort(self, graph, indegree):

        q = deque()

        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)

        result = []

        while q:
            node = q.popleft()
            result.append(node)

            for nei in graph[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        if len(result) != len(indegree):
            return []

        return result
