import random

def simulate_zkp(trials: int = 20, knows_password: bool = True) -> float:
    success_count = 0

    for _ in range(trials):
        # Alice picks a random exit (A or B)
        path_entered = random.choice(['A', 'B'])
        # Bob issues a random challenge (ask for A or B)
        challenge = random.choice(['A', 'B'])

        if knows_password:
            # Honest prover can always produce the required exit
            success = True
        else:
            # Attacker succeeds only when its random guess matches the challenge
            success = path_entered == challenge

        if success:
            success_count += 1

    return success_count / trials


if __name__ == "__main__":
    n_trials = 20

    honest_prob = simulate_zkp(trials=n_trials, knows_password=True)
    malicious_prob = simulate_zkp(trials=n_trials, knows_password=False)

    print(f"Honest prover success rate   : {honest_prob*100:.2f}% "
          f"({honest_prob*n_trials:.0f}/{n_trials})")
    print(f"Malicious prover success rate: {malicious_prob*100:.2f}% "
          f"({malicious_prob*n_trials:.0f}/{n_trials})")
