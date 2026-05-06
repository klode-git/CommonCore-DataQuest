import random

def gen_player_achievements() -> set[str]:
    achievements_pool = [
        "Crafting Genius", "World Savior", "Master Explorer",
        "Collector Supreme", "Untouchable", "Boss Slayer", "Strategist",
        "Speed Runner", "Survivor", "Treasure Hunter", "First Steps", "Sharp Mind",
        "Unstoppable", "Hidden Path Finder"
    ]

    count = random.randint(3, 9)
    return set(random.sample(achievements_pool, count))

def main() -> None:
    print("=== Achievement Tracker System ===")

    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    # Print players
    for name, ach in players.items():
        print(f"Player {name}: {ach}")

    # All distinct achievements (union)
    all_achievements = set()
    for ach in players.values():
        all_achievements = all_achievements.union(ach)

    print(f"All distinct achievements: {all_achievements}")

    # Common achievements (intersection)
    common = None
    for ach in players.values():
        if common is None:
            common = ach
        else:
            common = common.intersection(ach)

    print(f"Common achievements: {common}")

    # Unique achievements per player
    for name, ach in players.items():
        others = set()
        for other_name, other_ach in players.items():
            if other_name != name:
                others = others.union(other_ach)

        unique = ach.difference(others)
        print(f"Only {name} has: {unique}")

    # Missing achievements per player
    for name, ach in players.items():
        missing = all_achievements.difference(ach)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()