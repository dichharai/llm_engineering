from collections import deque
from typing import Optional
import unittest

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
    """
    Unit tests for the DeepCopy class.
    """
    
    def setUp(self):
        """
        Set up the test environment with a sample graph.
        """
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
        """
        Test the clone_graph method to ensure it correctly clones the graph.
        """
        cloned_graph = self.dc.clone_graph(self.n1)
        
        # Check if the cloned graph is not the same as the original graph
        self.assertIsNot(cloned_graph, self.n1)
        
        # Check if the values of nodes in the cloned graph match the original graph
        queue = deque([cloned_graph])
        visited = set([cloned_graph.val])
        
        while queue:
            node = queue.popleft()
            for neighbor in node.neighbors:
                if neighbor.val not in visited:
                    visited.add(neighbor.val)
                    queue.append(neighbor)
                    
                # Check if there is a corresponding neighbor in the original graph
                original_neighbors = {n.val for n in self.n1.neighbors}
                cloned_neighbors = {n.val for n in node.neighbors}
                self.assertEqual(cloned_neighbors, original_neighbors)

        # Check if the number of neighbors for each node matches
        for original_node in [self.n1, self.n2, self.n3, self.n4]:
            original_neighbors = {n.val for n in original_node.neighbors}
            cloned_neighbors = {n.val for n in self.dc.clone_graph(original_node).neighbors}
            self.assertEqual(len(original_neighbors), len(cloned_neighbors))

    def test_print_graph(self):
        """
        Test the print_graph method to ensure it prints the graph correctly.
        """
        output = []
        print_graph_backup = deepcopy(DeepCopy.print_graph)
        def mock_print_graph(node):
            output.append(DepCopy().print_graph(node))
        
        DeepCopy.print_graph = mock_print_graph
        self.dc.print_graph(self.n1)
        DeepCopy.print_graph = print_graph_backup
        
        expected_output = "1->2->4->3\n2->1->3\n3->4->2\n4->1->3\n"
        self.assertEqual(''.join(output), expected_output)

if __name__ == '__main__':
    unittest.main()