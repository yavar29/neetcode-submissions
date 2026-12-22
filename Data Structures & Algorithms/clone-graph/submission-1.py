class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        # Pass 1: DFS only creates the copied nodes
        dict = {}

        def dfs(curr):
            if curr in dict:
                return dict[curr]
            dict[curr] = Node(curr.val)
            for nei in curr.neighbors:
                dfs(nei)

        dfs(node)

        # Pass 2: attach neighbors outside DFS
        for old_node, copy in dict.items():
            for nei in old_node.neighbors:
                copy.neighbors.append(dict[nei])

        return dict[node]