import random
import time
import matplotlib.pyplot as plt
import sys 

sys.setrecursionlimit(20000)

def partition(arr, low, high):
    pivot = arr[high]  # pivot is the last element
    i = low - 1        # i tracks boundary of smaller elements

    # loop through the array and move smaller elements to the left
    for j in range(low, high):
        if arr[j] <= pivot:  # helps group duplicates
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # finally place pivot after the last smaller element
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def randomized_quicksort_recursive(arr, low, high): # Pivot is chosen randomly

    if low >= high:  # base case: 0 or 1 element
        return

    pivot_index = random.randint(low, high) # choose pivot randomly and move it to end
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    # partition the array
    p = partition(arr, low, high)

    # recursively sort left and right subarrays
    randomized_quicksort_recursive(arr, low, p - 1)
    randomized_quicksort_recursive(arr, p + 1, high)

def randomized_quicksort(arr): # Pivot is chosen randomly

    if len(arr) <= 1:  # if array length is 0 or 1
        return

    randomized_quicksort_recursive(arr, 0, len(arr) - 1)

def deterministic_quicksort_first_pivot_recursive(arr, low, high):

    if low >= high: # base case: 0 or 1 element
        return

    # first element is pivot, move it to end to reuse same partition logic
    arr[low], arr[high] = arr[high], arr[low]

    # partition the array
    p = partition(arr, low, high)

    # recursively sort left and right subarrays
    deterministic_quicksort_first_pivot_recursive(arr, low, p - 1)
    deterministic_quicksort_first_pivot_recursive(arr, p + 1, high)

def deterministic_quicksort_first_pivot(arr):

    if len(arr) <= 1: # if array length is 0 or 1
        return

    deterministic_quicksort_first_pivot_recursive(arr, 0, len(arr) - 1)

def generate_datasets(n):

    random_arr = [random.randint(1, 10**6) for _ in range(n)]
    sorted_arr = list(range(n))
    reverse_arr = list(range(n, 0, -1))
    repeated_arr = [42] * n

    return {
        "Random": random_arr,
        "Sorted": sorted_arr,
        "Reverse": reverse_arr,
        "Repeated": repeated_arr
    }

def time_function(sort_fn, arr):

    arr_copy = arr[:]
    start = time.perf_counter()
    sort_fn(arr_copy)
    end = time.perf_counter()

    if arr_copy != sorted(arr):
        raise Exception("Sorting failed, output is not sorted!")

    return end - start

def run_experiment(n=10000, trials=3):

    datasets = generate_datasets(n)
    results_randomized = {}
    results_deterministic = {}

    for name, data in datasets.items():
        rand_times = []
        det_times = []

        for _ in range(trials):
            rand_times.append(time_function(randomized_quicksort, data))
            det_times.append(time_function(deterministic_quicksort_first_pivot, data))

        results_randomized[name] = sum(rand_times) / trials
        results_deterministic[name] = sum(det_times) / trials

    print(f"\nAverage Time over {trials} trials (n={n})")
    for case in datasets.keys():
        print(
            f"{case:8} | Randomized: {results_randomized[case]:.6f}s | "
            f"Deterministic: {results_deterministic[case]:.6f}s"
        )

    labels = list(datasets.keys())
    rand_vals = [results_randomized[x] for x in labels]
    det_vals = [results_deterministic[x] for x in labels]

    x = list(range(len(labels)))
    width = 0.35

    plt.figure(figsize=(8, 5))
    plt.bar([i - width / 2 for i in x], rand_vals, width=width, label="Randomized Quicksort")
    plt.bar([i + width / 2 for i in x], det_vals, width=width, label="Deterministic (First Pivot)")

    plt.xticks(x, labels)
    plt.ylabel("Time (seconds)")
    plt.title(f"Randomized vs Deterministic Quicksort (n={n})")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_experiment(n=10000, trials=3)