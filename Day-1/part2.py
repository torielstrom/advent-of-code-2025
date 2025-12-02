#!/usr/bin/env python3

def count_zeros_in_rotation(start_pos, direction, distance):
    """Count how many times we hit 0 during a rotation (including the final position)."""
    count = 0
    pos = start_pos
    for _ in range(distance):
        if direction == 'L':
            pos = (pos - 1) % 100
        else:  # R
            pos = (pos + 1) % 100
        if pos == 0:
            count += 1
    return count, pos

# Read input from file
with open('input.txt') as f:
    lines = [line.strip() for line in f if line.strip()]

# Part 1: Count only final positions at 0
position = 50
zero_count_part1 = 0

for line in lines:
    direction = line[0]
    distance = int(line[1:])

    if direction == 'L':
        position = (position - distance) % 100
    else:
        position = (position + distance) % 100

    if position == 0:
        zero_count_part1 += 1

print(f"Part 1: {zero_count_part1}")

# Part 2: Count every click that lands on 0
position = 50
zero_count_part2 = 0

for line in lines:
    direction = line[0]
    distance = int(line[1:])

    zeros, position = count_zeros_in_rotation(position, direction, distance)
    zero_count_part2 += zeros

print(f"Part 2: {zero_count_part2}")
