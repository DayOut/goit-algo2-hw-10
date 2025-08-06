import random
import time
import matplotlib.pyplot as plt
from typing import List, Callable

def create_array(size: int) -> List[int]:
    return [random.randint(0, size) for _ in range(size)]

def randomized_quick_sort(arr: List[int]) -> List[int]:
    """Опорний елемент (pivot) обирається випадковим чином."""
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return randomized_quick_sort(left) + middle + randomized_quick_sort(right)

def deterministic_quick_sort(arr: List[int]) -> List[int]:
    """Опорний елемент обирається за фіксованим правилом: середній елемент."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)

def benchmark(
    sort_func: Callable[[List[int]], List[int]],
    arr: List[int],
    repeats: int = 5
) -> float:
    total_time = 0.0
    for _ in range(repeats):
        arr_copy = arr.copy()
        start = time.monotonic()
        sort_func(arr_copy)
        end = time.monotonic()
        total_time += end - start
    return total_time / repeats

if __name__ == "__main__":
    tests = [10_000, 50_000, 100_000, 500_000]
    random_times = []
    determ_times = []

    for size in tests:
        arr = create_array(size)
        avg_random_time = benchmark(randomized_quick_sort, arr)
        avg_determ_time = benchmark(deterministic_quick_sort, arr)

        random_times.append(avg_random_time)
        determ_times.append(avg_determ_time)

        print(f"Розмір масиву: {size}")
        print(f"Рандомізований QuickSort: {avg_random_time:.4f} c")
        print(f"Детермінований QuickSort: {avg_determ_time:.4f} c")

    plt.figure(figsize=(10, 6))
    plt.plot(tests, random_times, label="Рандомізований QuickSort", marker="o")
    plt.plot(tests, determ_times, label="Детермінований QuickSort", marker="s")
    plt.xlabel("Розмір масиву")
    plt.ylabel("Середній час виконання (секунди)")
    plt.title("Порівняння швидкості QuickSort")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()