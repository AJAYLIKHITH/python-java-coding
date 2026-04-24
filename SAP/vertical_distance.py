def verticalWidth(root):
    if not root:
        return 0

    hd_set = set()

    def dfs(node, hd):
        if not node:
            return
        hd_set.add(hd)
        dfs(node.left, hd - 1)
        dfs(node.right, hd + 1)

    dfs(root, 0)
    return len(hd_set)