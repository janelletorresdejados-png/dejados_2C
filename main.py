def build_unsorted_array(full_name: str) -> list[str]:
    unsorted = []
    for char in full_name.lower():
        if char.isalpha() and char not in unsorted:
            unsorted.append(char)
    return unsorted


def bubble_sort(arr: list[str]) -> list[str]:
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        if not swapped:
            break
    return sorted_arr


def main():
    full_name = "Janelle Dejados"

    # Exclude names containing symbols (only alphabetic letters and spaces allowed)
    if not all(char.isalpha() or char.isspace() for char in full_name):
        print(f"Excluded '{full_name}': Name contains symbols.")
        return

    unsorted_array = build_unsorted_array(full_name)
    sorted_array = bubble_sort(unsorted_array)

    print("Full Name:", full_name)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:", sorted_array)


if __name__ == "__main__":
    main()