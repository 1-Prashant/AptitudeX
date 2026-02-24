"""Randomizer utilities."""
import random


def weighted_choice(items, weights):
    return random.choices(items, weights=weights, k=1)[0]


def shuffle_list(lst):
    shuffled = lst.copy()
    random.shuffle(shuffled)
    return shuffled