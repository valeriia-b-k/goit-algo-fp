from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple


items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


@dataclass(frozen=True)
class Food:
    name: str
    cost: int
    calories: int

    @property
    def ratio(self) -> float:
        return self.calories / self.cost


def greedy_algorithm(items_dict: Dict[str, Dict[str, int]], budget: int) -> Dict:

    if budget < 0:
        raise ValueError("budget must be >= 0")

    foods: List[Food] = [
        Food(name, data["cost"], data["calories"]) for name, data in items_dict.items()
    ]
    foods.sort(key=lambda f: f.ratio, reverse=True)

    chosen: List[str] = []
    total_cost = 0
    total_calories = 0
    remaining = budget

    for f in foods:
        if f.cost <= remaining:
            chosen.append(f.name)
            remaining -= f.cost
            total_cost += f.cost
            total_calories += f.calories

    return {
        "chosen_items": chosen,
        "total_cost": total_cost,
        "total_calories": total_calories,
        "remaining_budget": remaining,
    }


def dynamic_programming(items_dict: Dict[str, Dict[str, int]], budget: int) -> Dict:

    if budget < 0:
        raise ValueError("budget must be >= 0")

    foods: List[Food] = [
        Food(name, data["cost"], data["calories"]) for name, data in items_dict.items()
    ]
    n = len(foods)

    K = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost_i = foods[i - 1].cost
        cal_i = foods[i - 1].calories

        for b in range(0, budget + 1):
            K[i][b] = K[i - 1][b]

            if cost_i <= b:
                K[i][b] = max(K[i][b], cal_i + K[i - 1][b - cost_i])

    chosen: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if K[i][b] != K[i - 1][b]:
            chosen.append(foods[i - 1].name)
            b -= foods[i - 1].cost

    chosen.reverse()

    total_cost = sum(items_dict[name]["cost"] for name in chosen)
    total_calories = sum(items_dict[name]["calories"] for name in chosen)

    return {
        "chosen_items": chosen,
        "total_cost": total_cost,
        "total_calories": total_calories,
        "remaining_budget": budget - total_cost,
    }


if __name__ == "__main__":
    budget = 100

    g = greedy_algorithm(items, budget)
    d = dynamic_programming(items, budget)

    print("Budget:", budget)
    print("\nGreedy result:")
    print(g)

    print("\nDP result:")
    print(d)
