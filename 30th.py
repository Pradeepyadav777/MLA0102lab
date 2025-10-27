# ontology_subclasses.py

def build_graph(triples):
    # triples like ("A","subclass","B")
    graph = {}
    for a,rel,b in triples:
        if rel != "subclass": continue
        graph.setdefault(b, []).append(a)  # edge: parent -> child (so we can find subclasses)
    return graph

def all_subclasses(graph, cls):
    res = set()
    stack = [cls]
    while stack:
        cur = stack.pop()
        for child in graph.get(cur, []):
            if child not in res:
                res.add(child)
                stack.append(child)
    return res

def is_subclass(graph, a, b):
    # is a subclass of b? check reachable from b to a
    return a in all_subclasses(graph, b)

if __name__ == "__main__":
    triples = [
        ("Dog","subclass","Mammal"),
        ("Cat","subclass","Mammal"),
        ("Mammal","subclass","Animal"),
        ("Bird","subclass","Animal"),
        ("Sparrow","subclass","Bird")
    ]
    g = build_graph(triples)
    print("Subclasses of Animal:", all_subclasses(g, "Animal"))
    print("Is 'Dog' subclass of 'Animal'?", is_subclass(g,"Dog","Animal"))
    print("Is 'Sparrow' subclass of 'Mammal'?", is_subclass(g,"Sparrow","Mammal"))
