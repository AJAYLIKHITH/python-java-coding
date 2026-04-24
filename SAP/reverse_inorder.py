class Solution:

    def populateNext(self, root):
        self.next_node = None  # This keeps track of the in-order successor

        def reverse_inorder(node):
            if not node:
                return
            reverse_inorder(node.right)
            
            # Set current node's next to previously visited node
            node.next = self.next_node
            
            # Update next_node to current
            self.next_node = node
            
            reverse_inorder(node.left)

        reverse_inorder(root)