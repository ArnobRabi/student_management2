"""Console application for searching an ascending list with binary search."""


def parse_integer_list(text: str) -> list[int]:
    """Parse integers separated by spaces or commas."""
    values = text.replace(",", " ").split()
    if not values:
        raise ValueError("Enter at least one integer.")

    try:
        return [int(value) for value in values]
    except ValueError as exc:
        raise ValueError(
            "Enter only integers separated by spaces or commas."
        ) from exc


def binary_search(values: list[int], target: int) -> tuple[int | None, list[int]]:
    """Return the target's zero-based index and the middle values checked."""
    left = 0
    right = len(values) - 1
    checked_values = []

    while left <= right:
        middle = left + (right - left) // 2
        middle_value = values[middle]
        checked_values.append(middle_value)

        if middle_value == target:
            return middle, checked_values
        if middle_value < target:
            left = middle + 1
        else:
            right = middle - 1

    return None, checked_values


def main() -> None:
    while True:
        try:
            values = parse_integer_list(
                input("Enter ascending integers (separated by spaces or commas): ")
            )
        except ValueError as exc:
            print(f"Invalid list: {exc}")
            continue

        if any(current > following for current, following in zip(values, values[1:])):
            print("Invalid list: values must be in ascending order.")
            continue
        break

    while True:
        try:
            target = int(input("Enter the target integer: "))
            break
        except ValueError:
            print("Invalid target: enter a whole number.")

    index, checked_values = binary_search(values, target)
    for value in checked_values:
        print(f"Checked middle value: {value}")

    if index is None:
        print("Not found.")
    else:
        print(f"Target found at position (1-based): {index + 1}")


if __name__ == "__main__":
    main()
