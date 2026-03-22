from algorithms import recursive_binary_search, iterative_binary_search, sequential_search
import random

print("*** Part 2: Randomized Tests ***")

arr = [random.randint(1, 100) for _ in range(20)]
target = random.choice(arr) if random.random() < 0.5 else 999
arr = sorted(arr)

print("Array:", arr)
print("Target:", target)

print("Recursive Binary Search:", recursive_binary_search(arr, target, 0, len(arr) - 1))
print("Iterative Binary Search:", iterative_binary_search(arr, target))
print("Sequential Search:", sequential_search(arr, target))

