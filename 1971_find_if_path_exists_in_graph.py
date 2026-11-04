from collections import defaultdict


class Solution:
    def validPath(
        self, n: int, edges: list[list[int]], source: int, destination: int
    ) -> bool:
        if source == destination:
            return True

        edge_map = defaultdict(set)
        for src, dest in edges:
            edge_map[src].add(dest)
            edge_map[dest].add(src)

        # no source or destination
        if source not in edge_map or destination not in edge_map:
            return False

        stack = [source]
        visited = set()
        while len(stack) > 0:
            cur = stack.pop()
            visited.add(cur)
            if cur == destination:
                return True
            connections = edge_map[cur]
            for connection in connections:
                if connection not in visited:
                    stack.append(connection)
        return False
