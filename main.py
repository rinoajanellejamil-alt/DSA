
"""
Cabalona part: Quick Sort with metrics 
"""

import random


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

