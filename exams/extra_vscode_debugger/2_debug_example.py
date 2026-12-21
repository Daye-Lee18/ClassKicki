"""VS Code breakpoint exercise. One comparison is intentionally wrong."""


def count_above(values, limit):
    count = 0
    for value in values:
        if value >= limit:
            count += 1
    return count


if __name__ == "__main__":
    print(count_above([8, 10, 12, 15], 10))
