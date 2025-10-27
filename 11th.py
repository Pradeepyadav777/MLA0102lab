# decision_tree.py
import math

def entropy(data):
    labels = [row[-1] for row in data]
    total = len(labels)
    return sum([-labels.count(l)/total * math.log(labels.count(l)/total, 2)
                for l in set(labels)])

def info_gain(data, attr):
    total_entropy = entropy(data)
    values = set([row[attr] for row in data])
    subset_entropy = 0
    for v in values:
        subset = [row for row in data if row[attr] == v]
        subset_entropy += len(subset)/len(data) * entropy(subset)
    return total_entropy - subset_entropy

def id3(data, attributes):
    labels = [row[-1] for row in data]
    if labels.count(labels[0]) == len(labels):
        return labels[0]
    if not attributes:
        return max(set(labels), key=labels.count)
    gains = [(info_gain(data, a), a) for a in attributes]
    best_attr = max(gains)[1]
    tree = {best_attr: {}}
    for val in set(row[best_attr] for row in data):
        subset = [row for row in data if row[best_attr] == val]
        tree[best_attr][val] = id3(subset, [a for a in attributes if a != best_attr])
    return tree

def print_tree(tree, indent=""):
    if isinstance(tree, dict):
        for k, v in tree.items():
            print(f"{indent}{k}:")
            for val, subtree in v.items():
                print(f"{indent}  {val} ->")
                print_tree(subtree, indent + "    ")
    else:
        print(f"{indent}Predict: {tree}")

if __name__ == "__main__":
    dataset = [
        ['Sunny', 'Hot', 'High', 'Weak', 'No'],
        ['Sunny', 'Hot', 'High', 'Strong', 'No'],
        ['Overcast', 'Hot', 'High', 'Weak', 'Yes'],
        ['Rain', 'Mild', 'High', 'Weak', 'Yes']
    ]
    tree = id3(dataset, [0,1,2,3])
    print_tree(tree)
