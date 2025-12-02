#!/usr/bin/env python3

def is_invalid_id(n):
    """Check if a number is made of some sequence of digits repeated at least twice."""
    s = str(n)
    length = len(s)

    # Try all possible base pattern lengths (1 to length//2)
    for pattern_len in range(1, length // 2 + 1):
        # Length must be divisible by pattern length
        if length % pattern_len != 0:
            continue

        repeat_count = length // pattern_len
        if repeat_count < 2:
            continue

        pattern = s[:pattern_len]
        # Check if the whole string is just this pattern repeated
        if pattern * repeat_count == s:
            return True

    return False

def find_invalid_ids_in_range(start, end):
    """Find all invalid IDs in the given range."""
    invalid_ids = set()

    # Determine the digit lengths we need to check
    start_len = len(str(start))
    end_len = len(str(end))

    # For each total number length that could appear in our range
    for total_len in range(start_len, end_len + 1):
        # For each possible base pattern length
        for pattern_len in range(1, total_len // 2 + 1):
            # Total length must be divisible by pattern length
            if total_len % pattern_len != 0:
                continue

            repeat_count = total_len // pattern_len
            if repeat_count < 2:
                continue

            # Generate all possible patterns of this length
            min_pattern = 10 ** (pattern_len - 1) if pattern_len > 1 else 1
            max_pattern = 10 ** pattern_len - 1

            for pattern_num in range(min_pattern, max_pattern + 1):
                # Create the repeated number
                pattern_str = str(pattern_num)
                repeated_str = pattern_str * repeat_count
                repeated = int(repeated_str)

                # Check if it falls within our range
                if start <= repeated <= end:
                    invalid_ids.add(repeated)

    return sorted(invalid_ids)

# Read input from file
with open('input.txt') as f:
    input_data = f.read().strip()

ranges = []
for part in input_data.split(','):
    start, end = part.split('-')
    ranges.append((int(start), int(end)))

# Find all invalid IDs
all_invalid_ids = set()
for start, end in ranges:
    invalid_ids = find_invalid_ids_in_range(start, end)
    if invalid_ids:
        print(f"{start}-{end}: {invalid_ids}")
    all_invalid_ids.update(invalid_ids)

print(f"\nTotal invalid IDs found: {len(all_invalid_ids)}")
print(f"Sum of all invalid IDs: {sum(all_invalid_ids)}")
