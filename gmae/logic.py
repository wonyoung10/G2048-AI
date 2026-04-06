def compress(line: list[int]) -> list[int]:
    return [num for num in line if num != 0]


def merge(line: list[int]) -> tuple[list[int], int]:
    merged = []
    score = 0
    skip = False

    for i in range(len(line)):
        if skip:
            skip = False
            continue

        if i + 1 < len(line) and line[i] == line[i + 1]:
            new_value = line[i] * 2
            merged.append(new_value)
            score += new_value
            skip = True
        else:
            merged.append(line[i])

    return merged, score


def pad(line: list[int], size: int) -> list[int]:
    return line + [0] * (size - len(line))


def move_line(line: list[int], size: int) -> tuple[list[int], int]:
    compressed = compress(line)
    merged, score = merge(compressed)
    result = pad(merged, size)
    return result, score