import unittest
from collections import deque
from typing import Optional

class Node:
    def __init__(self, val, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class DeepCopy:
    def clone_graph(self, node: Optional[Node]) -> Optional[Node]:
        if not node:
            return node

        queue = deque([node])
        clones = {node.val: Node(node.val)}

        while queue:
            curr = queue.popleft()
            curr_node = clones[curr.val]

            for neighbor in curr.neighbors:
                if neighbor.val not in clones:
                    clones[neighbor.val] = Node(neighbor.val)
                    queue.append(neighbor)

                curr_node.neighbors.append(clones[neighbor.val])

        return clones[node.val]

    @staticmethod
    def print_graph(node):
        if not node:
            print("No node present")
            return

        queue = deque([node])
        visited = set([node.val])

        while queue:
            node = queue.popleft()
            branch = f"{node.val}"
            for neighbor in node.neighbors:
                if neighbor.val not in visited:
                    visited.add(neighbor.val)
                    queue.append(neighbor)
                branch += f"->{neighbor.val}"

            print(branch)

class TestDeepCopy(unittest.TestCase):
    def setUp(self):
        self.n1 = Node(1)
        self.n2 = Node(2)
        self.n3 = Node(3)
        self.n4 = Node(4)
        self.n1.neighbors.extend([self.n2, self.n4])
        self.n2.neighbors.extend([self.n1, self.n3])
        self.n3.neighbors.extend([self.n4, self.n2])
        self.n4.neighbors.extend([self.n1, self.n3])

        self.dc = DeepCopy()

    def test_clone_graph(self):
        """Test the clone_graph method."""
        cloned_node = self.dc.clone_graph(self.n1)

        # Check if the cloned graph has the correct number of nodes
        self.assertEqual(len(cloned_node.neighbors), 2)
        
        # Check if the cloned graph has the correct number of neighbors for each node
        for i in range(4):
            node = self.n1 if i % 2 == 0 else self.n2 if i % 2 == 1 else self.n3 if i % 2 == 2 else self.n4
            cloned_node = getattr(self.dc, f'n{i+1}').__dict__
            node_dict = getattr(self, f'n{i+1}').__dict__
            self.assertEqual(len(cloned_node['neighbors']), len(node_dict['neighbors']))
            for neighbor in node.neighbors:
                self.assertIn(neighbor.val, [n.val for n in cloned_node['neighbors']])
        
        # Check if the cloned graph nodes are not the same object
        self.assertFalse(cloned_node is self.n1)

if __name__ == '__main__':
    unittest.main()