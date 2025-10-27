# expectiminimax.py

def expectiminimax(node):
    # node = ('max'/'min'/'chance', children)
    typ, val = node
    if typ == 'leaf':
        return val
    if typ == 'max':
        return max(expectiminimax(c) for c in val)
    if typ == 'min':
        return min(expectiminimax(c) for c in val)
    if typ == 'chance':
        # val is list of (prob, child)
        return sum(p * expectiminimax(c) for p, c in val)

if __name__ == "__main__":
    # Build small tree: root max -> two min children; each min has chance nodes to leaves
    tree = ('max', [
        ('min', [
            ('chance', [(0.5, ('leaf', 3)), (0.5, ('leaf', 6))]),
            ('chance', [(0.7, ('leaf', 2)), (0.3, ('leaf', 8))])
        ]),
        ('min', [
            ('chance', [(1.0, ('leaf', 4))]),
            ('chance', [(0.5, ('leaf', 5)), (0.5, ('leaf', 1))])
        ])
    ])
    val = expectiminimax(tree)
    print("Expectiminimax value at root:", val)
