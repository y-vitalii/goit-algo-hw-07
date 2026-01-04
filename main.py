class Node:
    def __init__(self, key):
        self.key = key       
        self.left = None     
        self.right = None  


def find_max(root: Node):
    if root is None:
        return None
    
    current = root
    while current.right is not None:   # йдемо по правих дітях
        current = current.right
    return current.key


def find_min(root: Node):
    if root is None:
        return None
    
    current = root
    while current.left is not None:    # йдемо по лівих дітях
        current = current.left
    return current.key


def sum_tree(root: Node) -> int:
    if root is None:
        return 0
    
    return root.key + sum_tree(root.left) + sum_tree(root.right)


root = Node(15)
root.left = Node(5)
root.right = Node(15)
root.left.left = Node(2)
root.left.right = Node(7)
root.right.right = Node(20)

print("max =", find_max(root))   
print("min =", find_min(root))   
print("sum =", sum_tree(root))
