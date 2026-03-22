from algorithms import recursive_binary_search, iterative_binary_search, sequential_search
import random
import time

print("*** Part 3: Runtime Experiment ***")
sizes = [10_000, 50_000, 100_000, 500_000, 1_000_000]

for size in sizes:
    arr = [random.randint(1, 1000000) for _ in range(size)]
    arr.sort()

    # Time sequential search
    
    start = time.time()                                      # Record start time
    sequential_search(arr, arr[-1])                          # Search for the last element in the list
    seq_time =time.time() - start                            # Record end time and calculate time passed
    
    # Time iterative binary search
    
    start = time.time()                                      # Record start time
    iterative_binary_search(arr, arr[-1])                    # Search for the last element
    iter_time = time.time() - start                          # Compute how long the search took
    
    # Time recursive binary search
    
    start = time.time()                                      # Record start time
    recursive_binary_search(arr, arr[-1], 0, len(arr) - 1)   # Search for the last element
    rec_time = time.time() - start                           # Compute how long the search took
    
    print(f"Size: {size}")
    print(f"  Sequential Search Time: {seq_time:.6f} seconds")
    print(f"  Iterative Binary Search Time: {iter_time:.6f} seconds")
    print(f"  Recursive Binary Search Time: {rec_time:.6f} seconds")
    print()
    
    