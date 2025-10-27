# trust_reputation.py

class Provider:
    def __init__(self, name):
        self.name = name
        self.reviews = []

    def add_feedback(self, score):  # score: 0 or 1 for neg/pos
        self.reviews.append(score)

    def trust_score(self):
        if not self.reviews: return 0.5
        return sum(self.reviews)/len(self.reviews)

class System:
    def __init__(self):
        self.providers = {}

    def add_provider(self, name):
        self.providers[name] = Provider(name)

    def feedback(self, name, score):
        self.providers[name].add_feedback(score)

    def reputation(self):
        return {name: p.trust_score() for name,p in self.providers.items()}

    def best_provider(self):
        rep = self.reputation()
        return max(rep.items(), key=lambda x:x[1])

if __name__ == "__main__":
    sys = System()
    sys.add_provider("P1"); sys.add_provider("P2"); sys.add_provider("P3")
    # clients give feedback
    for _ in range(10):
        sys.feedback("P1", 1 if random.random()<0.9 else 0)
        sys.feedback("P2", 1 if random.random()<0.6 else 0)
        sys.feedback("P3", 1 if random.random()<0.3 else 0)
    print("Reputations:", sys.reputation())
    print("Best provider:", sys.best_provider())
