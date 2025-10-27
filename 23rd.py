# bilateral_negotiation.py
import random
def negotiate(total=100, delta1=0.95, delta2=0.9, max_rounds=50):
    # Agents alternate offers: agent A starts
    round_no = 0
    offer_a = None
    while round_no < max_rounds:
        if round_no %2 == 0:
            # A proposes split (A_share, B_share)
            # Simple strategy: propose give self floor of (1 - delta) * total? use bargaining division
            share_a = int(total * (1 - (delta1**round_no)))
            share_a = max(0, min(total, share_a))
            offer = (share_a, total - share_a)
            proposer = 'A'
        else:
            share_b = int(total * (1 - (delta2**round_no)))
            share_b = max(0, min(total, share_b))
            offer = (total - share_b, share_b)
            proposer = 'B'
        # opponent evaluates with discounting
        if proposer == 'A':
            utility_b_if_accept = offer[1] * (delta2 ** round_no)
            # simple acceptance: accept if >= expected next round value (heuristic)
            expected_next = (total * (delta2 ** (round_no+1)))
            if utility_b_if_accept >= expected_next:
                return offer, round_no
        else:
            utility_a_if_accept = offer[0] * (delta1 ** round_no)
            expected_next = (total * (delta1 ** (round_no+1)))
            if utility_a_if_accept >= expected_next:
                return offer, round_no
        round_no += 1
    # fallback: split equally
    return (total//2, total - total//2), round_no

if __name__ == "__main__":
    agreement, rounds = negotiate()
    print("Agreement:", agreement, "Rounds:", rounds)
