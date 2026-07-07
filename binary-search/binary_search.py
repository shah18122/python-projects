"""
Two takes on binary search over a sorted list: a loop-based version and a
recursive one. Both halve the search space each step, so they find (or rule
out) an element in logarithmic time.
"""


def binary_search(arr, target):
    """Return the index of target in sorted arr, or -1 if not found. O(log n)."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr, target, low=0, high=None):
    """Recursive variant of binary search."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    return binary_search_recursive(arr, target, low, mid - 1)


if __name__ == "__main__":
    numbers = sorted(int(x) for x in input("Enter numbers separated by spaces: ").split())
    print("Sorted list:", numbers)
    target = int(input("Number to find: "))

    index = binary_search(numbers, target)
    if index == -1:
        print(f"{target} is not in the list.")
    else:
        print(f"Found {target} at index {index} (iterative).")
        print(f"Recursive check: index {binary_search_recursive(numbers, target)}.")
