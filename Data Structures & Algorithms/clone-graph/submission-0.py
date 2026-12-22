"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        

        # main idea
        #create copy of each nodes using dfs and store neighbors in the copy
        # in the same dfs function

        if not node: return None

        dict={}

        def dfs(node):
            if node in dict:
                return dict[node]
            
            # create a copy of the current node
            copy = Node(node.val)

            # add that copy to the dict
            dict[node]=copy

            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy

        return dfs(node)




