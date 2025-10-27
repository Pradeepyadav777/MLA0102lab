# backward_chaining.py
class KnowledgeBase:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, head, body):
        self.rules.append((head, body))

    def backward_chain(self, goal, seen=None):
        if seen is None:
            seen = set()
        if goal in self.facts:
            return True
        if goal in seen:
            return False
        seen.add(goal)
        for head, body in self.rules:
            if head == goal:
                if all(self.backward_chain(b, seen) for b in body):
                    return True
        return False

if __name__ == "__main__":
    kb = KnowledgeBase()
    kb.add_rule("vertebrate(A)", ["mammal(A)"])
    kb.add_rule("animal(A)", ["vertebrate(A)"])
    kb.add_rule("bird(A)", ["vertebrate(A)", "flying(A)"])
    kb.add_fact('vertebrate("duck")')
    kb.add_fact('flying("duck")')
    kb.add_fact('mammal("cat")')

    query = 'bird("duck")'
    print(f"Can we derive {query}? ->", kb.backward_chain(query))
