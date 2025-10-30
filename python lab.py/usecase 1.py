def find_winning_strategy(max_cards, moves=[1, 2, 4]):
    outcomes = [False] * (max_cards + 1)
    outcomes[0] = False
    for n in range(1, max_cards + 1):
        can_move_to_losing = False
        for move in moves:
            prev_state = n - move
            if prev_state >= 0:
                if not outcomes[prev_state]:
                    can_move_to_losing = True
                    break
        outcomes[n] = can_move_to_losing
    return outcomes

N = 15
results = find_winning_strategy(N)

print(f"--- Winning Strategy (Moves: 1, 2, 4) up to {N} Cards ---")
print(f"{'Cards':<5} | {'Outcome':<7}")
print("-" * 15)

for i in range(N + 1):
    outcome_str = "Win" if results[i] else "Loss"
    print(f"{i:<5} | {outcome_str:<7}")
