class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree_from_input():
    data = input("Enter tree nodes in level order, use None for empty nodes: ").strip().split()
    if not data or data[0].lower() == "none":
        return None

    root = TreeNode(data[0])
    queue = [root]
    index = 1

    while queue and index < len(data):
        node = queue.pop(0)

        if index < len(data):
            left_val = data[index]
            index += 1
            if left_val.lower() != "none":
                node.left = TreeNode(left_val)
                queue.append(node.left)

        if index < len(data):
            right_val = data[index]
            index += 1
            if right_val.lower() != "none":
                node.right = TreeNode(right_val)
                queue.append(node.right)

    return root


def print_tree_level_order(root):
    if not root:
        print("Tree is empty")
        return

    queue = [root]
    result = []
    while queue:
        node = queue.pop(0)
        result.append(str(node.value))
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    print("Level order:", " ".join(result))


if __name__ == "__main__":
    root = build_tree_from_input()
    print_tree_level_order(root)
