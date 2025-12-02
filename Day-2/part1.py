#!/usr/bin/env python3

def is_invalid_id(n):
    """Check if a number is made of some sequence of digits repeated twice."""
    s = str(n)
    length = len(s)

    # Must have even length to be a repeated sequence
    if length % 2 != 0:
        return False

    half = length // 2
    # Check if first half equals second half
    return s[:half] == s[half:]

def find_invalid_ids_in_range(start, end):
    """Find all invalid IDs in the given range."""
    invalid_ids = []

    # Determine the digit lengths we need to check
    start_len = len(str(start))
    end_len = len(str(end))

    # For each possible half-length
    for half_len in range(1, (end_len // 2) + 2):
        # The full number will have 2 * half_len digits
        full_len = 2 * half_len

        # Generate range of half-numbers to check
        min_half = 10 ** (half_len - 1) if half_len > 1 else 1
        max_half = 10 ** half_len - 1

        for half_num in range(min_half, max_half + 1):
            # Create the repeated number
            repeated = int(str(half_num) * 2)

            # Check if it falls within our range
            if start <= repeated <= end:
                invalid_ids.append(repeated)

    return invalid_ids

# Read input from file
with open('input.txt') as f:
    input_data = f.read().strip()

ranges = []
for part in input_data.split(','):
    start, end = part.split('-')
    ranges.append((int(start), int(end)))

# Find all invalid IDs
all_invalid_ids = []
for start, end in ranges:
    invalid_ids = find_invalid_ids_in_range(start, end)
    if invalid_ids:
        print(f"{start}-{end}: {invalid_ids}")
    all_invalid_ids.extend(invalid_ids)

print(f"\nAll invalid IDs: {sorted(all_invalid_ids)}")
print(f"Sum of all invalid IDs: {sum(all_invalid_ids)}")
