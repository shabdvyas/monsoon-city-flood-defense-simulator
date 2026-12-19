"""Monsoon City Flood Defense Simulator

Manage drains, pumps and embankments to protect a city through an intense monsoon season.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


@dataclass
class City:
    population: int = 50000
    budget: float = 900.0      # lakh rupees / credits
    happiness: float = 62.0
    capacity: float = 55.0     # drainage capacity score
    safety: float = 60.0
    month: int = 0

POLICIES = [
    ("Expand drainage", 180, 9, 2, 4),
    ("Hire frontline staff", 120, 3, 3, 7),
    ("Public awareness drive", 60, 1, 5, 3),
    ("Repair old infrastructure", 150, 7, 1, 5),
    ("Emergency reserve fund", 100, 0, 2, 8),
]

def choose_policy(c, rng):
    affordable = [x for x in POLICIES if x[1] <= c.budget]
    if not affordable: return None
    # Prioritise safety when risk is high, capacity otherwise.
    key = (lambda x: x[4]) if c.safety < 55 else (lambda x: x[2] + x[3])
    return max(affordable, key=key)

def monthly_tick(c, rng):
    c.month += 1
    income = c.population / 1000 * rng.uniform(2.6, 3.4)
    c.budget += income
    policy = choose_policy(c, rng)
    if policy:
        name, cost, cap, hap, saf = policy
        c.budget -= cost; c.capacity += cap; c.happiness += hap; c.safety += saf
    else:
        name = "No policy (budget too low)"
    pressure = rng.uniform(2, 9)  # flooding pressure this month
    strain = max(0.0, pressure + c.population / 25000 - c.capacity / 12)
    c.happiness = max(0, min(100, c.happiness - strain + rng.uniform(-1, 2)))
    c.safety = max(0, min(100, c.safety - pressure * 0.55 + rng.uniform(0, 2)))
    c.capacity = max(10, c.capacity - rng.uniform(0.5, 2.0))
    growth = int(c.population * (0.004 if c.happiness > 55 else -0.002))
    c.population += growth
    print(f"Month {c.month:2d} | {name:28s} | pop {c.population:,} "
          f"budget {c.budget:7.0f} happy {c.happiness:5.1f} "
          f"capacity {c.capacity:5.1f} safety {c.safety:5.1f}")
    return c.safety > 15 and c.happiness > 15

def grade(c):
    score = c.happiness * 0.4 + c.safety * 0.4 + min(c.capacity, 100) * 0.2
    label = "Excellent" if score >= 75 else "Stable" if score >= 55 else "Struggling"
    return score, label

def main():
    rng = random.Random(11); c = City()
    print("Monsoon City Flood Defense Simulator - autoplay demo")
    print("Managing Monsoon City against flooding for 18 months.\n")
    for _ in range(18):
        if not monthly_tick(c, rng):
            print("\nCrisis! Emergency measures are needed."); break
    score, label = grade(c)
    print(f"\nFinal score {score:.1f}/100 - {label}")
    print(f"Population {c.population:,}, budget {c.budget:.0f}, "
          f"happiness {c.happiness:.0f}, safety {c.safety:.0f}")


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()
