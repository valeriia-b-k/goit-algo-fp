import random
from collections import Counter


def simulate_two_dice(n_rolls: int, seed: int | None = 42) -> Counter:
    if seed is not None:
        random.seed(seed)

    sums = []
    for _ in range(n_rolls):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        sums.append(d1 + d2)

    return Counter(sums)


def main():
    N = 200_000  # кількість симуляцій
    counts = simulate_two_dice(N)

    analytic_ways = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }

    print(f"Кількість симуляцій: {N}\n")
    print("Сума | Monte-Carlo ймовірність | Аналітична ймовірність")
    print("-" * 60)

    for s in range(2, 13):
        mc_prob = counts[s] / N * 100
        an_prob = analytic_ways[s] / 36 * 100
        print(
            f"{s:>4} | "
            f"{mc_prob:>7.2f}% ({counts[s]}/{N}) | "
            f"{an_prob:>7.2f}% ({analytic_ways[s]}/36)"
        )


if __name__ == "__main__":
    main()
