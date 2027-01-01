# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([root])
        ans = []
        level = 0
        while queue:
            group = []
            for i in range(len(queue)):
                ready = queue.popleft()
                group.append(ready.val)
                if ready.left:
                    queue.append(ready.left)
                if ready.right:
                    queue.append(ready.right)
            ans.append(group)
            level += 1
        return ans