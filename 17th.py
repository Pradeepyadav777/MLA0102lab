# perfect_tree_minimax.py

def minimax_tree(values):
    # values: list of 4 leaf utilities (left-to-right)
    # Tree: root (max), children (min), leaves
    # Build full tree for depth=2 (root->min->leaf)
    # Level order: leaves are at depth 2
    # Compute min at children then max at root
    left_min = min(values[0], values[1])
    right_min = min(values[2], values[3])
    root_val = max(left_min, right_min)
    # root chooses left if left_min >= right_min
    choice = 'Left' if left_min >= right_min else 'Right'
    return root_val, choice, (left_min, right_min)

if __name__ == "__main__":
    leaves = [3, 5, 2, 9]  # example
    value, choice, mins = minimax_tree(leaves)
    print("Leaf values:", leaves)
    print("Child mins:", mins)
    print("Root (max) value:", value, "-> choose", choice)
