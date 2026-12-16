from collections import defaultdict
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for crs, y in prerequisites:
            adj[crs].append(y)

        vis = set()
        path_vis = set()

        def has_cycle(crs: int) -> bool:
            if crs in path_vis:
                return True
            if crs in vis:
                return False

            path_vis.add(crs)

            for y in adj[crs]:
                if has_cycle(y):
                    return True

            path_vis.remove(crs)
            vis.add(crs)
            return False

        for c in range(numCourses):
            if c not in vis:
                if has_cycle(c):
                    return False

        return True