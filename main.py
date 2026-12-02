


import os
import random
import time

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "group4_library_book_ids.txt")


"""
Cabalona part: Quick Sort with metrics 
"""

def _median_of_three(a, lo, hi, counter):
    """Return the median VALUE of three randomly chosen elements in a[lo..hi].

    Random sampling protects against patterns (sorted, reversed, "organ
    pipe") that can fool a fixed first/middle/last median-of-three.

    counter is a one-item list [comparisons] so we can update it in place.
    """
    if hi - lo < 2:
        x, y, z = a[lo], a[lo], a[hi]
    else:
        x = a[random.randint(lo, hi)]
        y = a[random.randint(lo, hi)]
        z = a[random.randint(lo, hi)]

    counter[0] += 1
    if x < y:
        counter[0] += 1
        if y < z:
            return y          # x < y < z
        counter[0] += 1
        if x < z:
            return z          # x < z <= y
        return x              # z <= x < y
    else:
        counter[0] += 1
        if x < z:
            return x          # y <= x < z
        counter[0] += 1
        if y < z:
            return z          # y < z <= x
        return y              # z <= y <= x


def quick_sort(arr):
    """Sort arr with Quick Sort.

    Returns:
        (sorted_list, comparisons, movements)
    """
    a = list(arr)                 # work on a copy
    comparisons = [0]             # list so helper can modify it
    movements = 0

    stack = [(0, len(a) - 1)]     # ranges (lo, hi) still to be sorted

    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        pivot = _median_of_three(a, lo, hi, comparisons)

        # 3-way partition:
        #   a[lo..lt-1]  < pivot
        #   a[lt..i-1]  == pivot
        #   a[gt+1..hi]  > pivot
        lt, i, gt = lo, lo, hi
        while i <= gt:
            comparisons[0] += 1
            if a[i] < pivot:
                if lt != i:
                    a[lt], a[i] = a[i], a[lt]
                    movements += 1
                lt += 1
                i += 1
            else:
                comparisons[0] += 1
                if a[i] > pivot:
                    if i != gt:
                        a[i], a[gt] = a[gt], a[i]
                        movements += 1
                    gt -= 1
                else:
                    i += 1        # equal to pivot, already in place

        left = (lo, lt - 1)
        right = (gt + 1, hi)

        # Push the larger part first so the smaller is processed next.
        if (left[1] - left[0]) > (right[1] - right[0]):
            stack.append(left)
            stack.append(right)
        else:
            stack.append(right)
            stack.append(left)

    return a, comparisons[0], movements


"""
Jamil: Bucket Sort with metrics
"""


def bucket_sort(arr):

    a = list(arr)

    comparisons = 0
    movements = 0

    if len(a) <= 1:
        return a, comparisons, movements

    min_value = a[0]
    max_value = a[0]

    for num in a[1:]:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num

    if min_value == max_value:
        return a, comparisons, movements

    bucket_count = max(1, int(len(a) ** 0.5))
    buckets = [[] for _ in range(bucket_count)]

    value_range = max_value - min_value + 1

    for num in a:
        index = ((num - min_value) * bucket_count) // value_range

        if index >= bucket_count:
            index = bucket_count - 1

        buckets[index].append(num)
        movements += 1

    for bucket in buckets:

        for i in range(1, len(bucket)):

            key = bucket[i]
            j = i - 1

            while j >= 0:
                comparisons += 1

                if bucket[j] > key:
                    bucket[j + 1] = bucket[j]
                    movements += 1
                    j -= 1
                else:
                    break

            bucket[j + 1] = key
            movements += 1

    sorted_list = []

    for bucket in buckets:
        for num in bucket:
            sorted_list.append(num)
            movements += 1

    return sorted_list, comparisons, movements


# =====================================================================
# Data loading
# =====================================================================

def load_book_ids(path=DATA_FILE):
    """Read integer accession IDs (newline, space or comma separated)."""
    with open(path, "r") as f:
        text = f.read().replace(",", " ")
    return [int(tok) for tok in text.split()]


# =====================================================================
# Options 1 and 2: run one algorithm and display its results
# =====================================================================

def run_algorithm(name, sort_func, book_ids):
    """Run sort_func, print sorted list + metrics, return the sorted list."""
    start = time.perf_counter()
    sorted_ids, comparisons, movements = sort_func(book_ids)
    elapsed = time.perf_counter() - start

    print(f"\n--- {name} ---")
    print("Sorted Book IDs:")
    print(sorted_ids)
    print(f"\nExecution time : {elapsed:.6f} seconds")
    print(f"Comparisons    : {comparisons}")
    print(f"Data movements : {movements}")
    return sorted_ids


# =====================================================================
# Option 3: Side-by-side performance benchmark table
# TODO (teammate): fill in this function.
# =====================================================================

def option_3_benchmark(book_ids):
    print("\nOption 3 (benchmark table) is not implemented yet.")
    # Your code here, e.g.:
    #   qs_sorted, qs_comp, qs_moves = quick_sort(book_ids)
    #   bs_sorted, bs_comp, bs_moves = bucket_sort(book_ids)
    #   ...time both and print a side-by-side table...


# =====================================================================
# Option 4: Domain Query - First 10 and Last 10 Book IDs in sorted order
# =====================================================================

def option_4_domain_query(book_ids, sorted_ids=None):
    """Display the first 10 and last 10 book IDs in sorted order."""
    if sorted_ids is None:                     # Option 1/2 not run yet
        sorted_ids, _, _ = quick_sort(book_ids)

    n = len(sorted_ids)
    k = min(10, n)

    print("\n" + "=" * 52)
    print(" OPTION 4 - DOMAIN QUERY: LIBRARY BOOK ID RANGE")
    print("=" * 52)
    print(f" Total books in catalog: {n}\n")

    print(f" First {k} Book IDs (lowest accession numbers):")
    for rank, bid in enumerate(sorted_ids[:k], start=1):
        print(f"   {rank:>2}. {bid}")

    print(f"\n Last {k} Book IDs (highest accession numbers):")
    for rank, bid in enumerate(sorted_ids[-k:], start=n - k + 1):
        print(f"   {rank:>{len(str(n))}}. {bid}")
    print("=" * 52)


# =====================================================================
# Main menu
# =====================================================================

def main():
    try:
        book_ids = load_book_ids()
    except FileNotFoundError:
        print(f"Could not find dataset: {DATA_FILE}")
        print("Put group4_library_book_ids.txt in the same folder as this file.")
        return

    print(f"Loaded {len(book_ids)} book IDs from {os.path.basename(DATA_FILE)}")
    sorted_ids = None          # remembers the latest result from Option 1 or 2

    while True:
        print("\n===== UNIVERSITY LIBRARY BOOK ID CATALOGER =====")
        print("1. Quick Sort")
        print("2. Bucket Sort")
        print("3. Performance Benchmark (side-by-side)")
        print("4. Domain Query (First 10 and Last 10 Book IDs)")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            sorted_ids = run_algorithm("Quick Sort", quick_sort, book_ids)
        elif choice == "2":
            sorted_ids = run_algorithm("Bucket Sort", bucket_sort, book_ids)
        elif choice == "3":
            option_3_benchmark(book_ids)
        elif choice == "4":
            option_4_domain_query(book_ids, sorted_ids)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
