from src.knapsack import ITEMS, brute_force
from src.greedy import greedy_by_ratio


def test_brute_force_respects_mass_limit():
    items = [
        {"name": "A", "mass": 2.0, "value": 100},
        {"name": "B", "mass": 3.0, "value": 120},
        {"name": "C", "mass": 1.0, "value": 50},
    ]

    selected, total_mass, total_value = brute_force(items, 4.0)

    assert total_mass <= 4.0
    assert total_value == 170
    assert len(selected) == 2


def test_greedy_respects_mass_limit():
    items = [
        {"name": "A", "mass": 2.0, "value": 100},
        {"name": "B", "mass": 3.0, "value": 120},
        {"name": "C", "mass": 1.0, "value": 50},
    ]

    selected, total_mass, total_value = greedy_by_ratio(items, 4.0)

    assert total_mass <= 4.0
    assert total_value > 0
    assert len(selected) > 0


def test_brute_force_finds_optimal_solution():
    items = [
        {"name": "A", "mass": 2.0, "value": 100},
        {"name": "B", "mass": 3.0, "value": 120},
        {"name": "C", "mass": 1.0, "value": 50},
    ]

    selected, total_mass, total_value = brute_force(items, 4.0)

    assert total_value == 170
    assert total_mass == 4.0

def test_brute_force_with_zero_mass_limit():
    selected, total_mass, total_value = brute_force(ITEMS, 0)

    assert selected == []
    assert total_mass == 0
    assert total_value == 0

def test_greedy_with_zero_mass_limit():
    selected, total_mass, total_value = greedy_by_ratio(ITEMS, 0)

    assert selected == []
    assert total_mass == 0
    assert total_value == 0