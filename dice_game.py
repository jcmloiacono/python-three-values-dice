"""Simulate a single-player dice exercise with three chosen values."""

import argparse
import random


def score_rolls(choices, rolls):
    choices, rolls = tuple(choices), tuple(rolls)
    if len(choices) != 3 or any(isinstance(v, bool) or not isinstance(v, int) for v in choices):
        raise ValueError('Choose exactly three integers.')
    if not rolls or any(isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 6 for v in rolls):
        raise ValueError('Rolls must contain at least one integer between 1 and 6.')
    matches = sum(value in choices for value in rolls)
    outcome = 'win' if matches * 2 > len(rolls) else 'draw' if matches * 2 == len(rolls) else 'loss'
    return matches, outcome


def play(choices, dice_count, rng):
    if isinstance(dice_count, bool) or not isinstance(dice_count, int) or dice_count < 1:
        raise ValueError('The number of dice must be a positive integer.')
    choices = tuple(choices)
    if len(choices) != 3 or any(isinstance(v, bool) or not isinstance(v, int) for v in choices):
        raise ValueError('Choose exactly three integers.')
    rolls = [rng.randint(1, 6) for _ in range(dice_count)]
    matches, outcome = score_rolls(choices, rolls)
    return rolls, matches, outcome


def main():
    parser = argparse.ArgumentParser(description='Simulate a three-values dice game.')
    parser.add_argument('--choices', type=int, nargs=3, required=True, metavar=('A', 'B', 'C'))
    parser.add_argument('--dice', type=int, required=True, help='number of dice (at least 1)')
    parser.add_argument('--seed', type=int, help='optional seed for repeatable rolls')
    args = parser.parse_args()
    try:
        rolls, matches, outcome = play(args.choices, args.dice, random.Random(args.seed))
    except ValueError as exc:
        parser.error(str(exc))
    print('Rolls:', ' '.join(map(str, rolls)))
    print(f'Matches: {matches} of {len(rolls)}')
    print({'win': 'Win.', 'draw': 'Draw.', 'loss': 'Loss.'}[outcome])


if __name__ == '__main__':
    main()
