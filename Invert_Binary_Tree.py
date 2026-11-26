# You are given the root of a binary tree root. Invert the binary tree and return its root.

# Example 1:



# Input: root = [1,2,3,4,5,6,7]

# Output: [1,3,2,7,6,5,4]
# Example 2:



# Input: root = [3,2,1]

# Output: [3,1,2]
# Example 3:

# Input: root = []

# Output: []

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#1. BFS
#gittikce derine inmek icin tree nin elemanlari sirayla bosaltilir yani queue pop olayi
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        queue = deque([root])
        while queue:
            node = queue.popleft()
            node.left, node.right = node.right, node.left
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root


#2. DFS
#aslinda mentalite olarak sondan baslayip basa gelmek oldugundan recursive cok iyi uyuyor.
#recursivede de once tum liste gezilir sonra geldiginde geriye dogru doner 
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None


        self.invertTree(root.left)
        self.invertTree(root.right)

        root.left, root.right = root.right, root.left

        return root