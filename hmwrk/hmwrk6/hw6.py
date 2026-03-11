###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                              #
###############################################################################

import random
import time

def bubble_sort(L: list) -> int:
    """
    Performs a bubble sort on list L. Will run in O(n) time for sorted inputs

    Args:
        L (list): A list to be sorted

    Returns:
        The number of swaps that were needed to sort this list
    """

    count = 0
    for j in range(len(L) - 1):
        swap_occured = False

        for i in range(len(L) - 1 - j):
            # Swapping if next item is smaller
            if L[i] > L[i+1]:
                L[i], L[i+1] = L[i+1], L[i]
                count += 1
                swap_occured = True

        # The list is sorted
        if not swap_occured:
            break

    return count

def insertion_sort(L: list) -> int:
    """
    Performs an insertion sort on list L. Will run in O(n) time for sorted inputs

    Args:
        L (list): A list to be sorted

    Returns:
        The number of swaps that were needed to sort this list
    """
    count = 0
    for i in range(len(L) - 0):

        # Putting L[i] in the correct spot
        for j in range(i):
            if not L[i] >= L[j]:
                count += 1
                L[i], L[j] = L[j], L[i]

    return count

def selection_sort(L: list) -> None:
    """
    Performs a selection sort on list L. Will run in O(n) time for sorted inputs

    Args:
        L (list): A list to be sorted

    Returns:
        The number of swaps that were needed to sort this list
    """
    count = 0
    for i in range(len(L) - 0):
        sorted = True
        max_index = 0

        for j in range(len(L) - i):
            # Checking if sorted
            if L[j-1] > L[j] and j > 0:
                sorted = False
            # Checking if this is the new max
            if L[j] > L[max_index]:
                max_index = j
        
        if sorted:
            break

        # Swapping the new max to its position
        L[-1-i], L[max_index] = L[max_index], L[-1-i]
        count += 1

    return count

def time_all_sorting_algorithms(L) -> tuple:
    """
    Times all the algorithms on list L, but does not mutate list L

    Args:
        L (list): The testing list

    Returns:
        (time of bubble sort, time of insertion sort, time of selection sort,
        bubble swaps, insertion swaps, selection swaps)
    """
    # Copies the data, so the original list isn't mutated
    bubble_copy = L[::]
    start = time.perf_counter()
    bubble_swaps = bubble_sort(bubble_copy)
    bubble_time = time.perf_counter() - start

    insertion_copy = L[::]
    start = time.perf_counter()
    insertion_swaps = insertion_sort(insertion_copy)
    insertion_time = time.perf_counter() - start

    selection_copy = L[::]
    start = time.perf_counter()
    selection_swaps = selection_sort(selection_copy)
    selection_time = time.perf_counter() - start

    return (bubble_time, insertion_time, selection_time, bubble_swaps, insertion_swaps, selection_swaps)

def print_timings() -> None:
    """ Prints a table with information about how well each of the sorting algorithms work """
    header = """

     Scenario      |List Size |    Bubble Sort     |   Insertion Sort   |     Selection      
    ------------------------------------------------------------------------------------------ 
                   |          |    Swaps, time     |    Swaps, time     |    Swaps, time     
    ------------------------------------------------------------------------------------------ 
    """
    print(header)

    start_size = 2000
    end_size = 7000
    increment = 1000

    for list_size in range(start_size, end_size, increment):
        data = [random.randint(1, 100) for _ in range(list_size)]

        bubble_time, insertion_time, selection_time, bubble_swap, insertion_swap, selection_swap = time_all_sorting_algorithms(data)
        
        output = f"      Random       |   {list_size}   | ({bubble_swap}, {bubble_time:.5f}) | ({insertion_swap}, {insertion_time:.5f}) | ({selection_swap}, {selection_time:.5f})"

        print(output)

    for list_size in range(start_size, end_size, increment):
        data = [random.randint(1, 100) for _ in range(list_size)]
        data.sort()

        bubble_time, insertion_time, selection_time, bubble_swap, insertion_swap, selection_swap = time_all_sorting_algorithms(data)
        
        output = f"      Sorted       |   {list_size}   | ({bubble_swap}, {bubble_time:.5f}) | ({insertion_swap}, {insertion_time:.5f}) | ({selection_swap}, {selection_time:.5f})"

        print(output)

    for list_size in range(start_size, end_size, increment):
        data = [random.randint(1, 100) for _ in range(list_size)]
        data.sort()
        data.reverse()

        bubble_time, insertion_time, selection_time, bubble_swap, insertion_swap, selection_swap = time_all_sorting_algorithms(data)
        
        output = f"     Reverse       |   {list_size}   | ({bubble_swap}, {bubble_time:.5f}) | ({insertion_swap}, {insertion_time:.5f}) | ({selection_swap}, {selection_time:.5f})"

        print(output)

    for list_size in range(start_size, end_size, increment):
        data = [random.randint(1, 100) for _ in range(list_size)]
        data.sort()

        last_5_percent = data[int(list_size - float(list_size) / 100.0 * 5.0):]
        first_95_percent = data[:int(list_size - float(list_size) / 100.0 * 5.0)]

        data = last_5_percent + first_95_percent

        bubble_time, insertion_time, selection_time, bubble_swap, insertion_swap, selection_swap = time_all_sorting_algorithms(data)
        
        output = f" Move end to front |   {list_size}   | ({bubble_swap}, {bubble_time:.5f}) | ({insertion_swap}, {insertion_time:.5f}) | ({selection_swap}, {selection_time:.5f})"

        print(output)

    for list_size in range(start_size, end_size, increment):
        data = [random.randint(1, 100) for _ in range(list_size)]
        data.sort()

        first_5_percent = data[:int(float(list_size) / 100.0 * 5.0)]
        last_95_percent = data[int(float(list_size) / 100.0 * 5.0):]

        data = last_95_percent + first_5_percent

        bubble_time, insertion_time, selection_time, bubble_swap, insertion_swap, selection_swap = time_all_sorting_algorithms(data)
        
        output = f" Move front to end |   {list_size}   | ({bubble_swap}, {bubble_time:.5f}) | ({insertion_swap}, {insertion_time:.5f}) | ({selection_swap}, {selection_time:.5f})"

        print(output)

if __name__ == "__main__":
    # Generate the table
    print_timings()

'''
Part 3: Conclusion

Based on your performance analysis, write a conclusion that addresses the following points:

1. Provide a ranking of the sorting algorithms based on their performance in each scenario. Which sorting algorithm performed best in each case (Random, Sorted, Reverse Order, Move End to Front, Move Front to End), and why do you think it performed better?

2. Explain how the number of swaps made by each algorithm affects both efficiency and time complexity across different scenarios.

3. Discuss the impact of the initial order of data on how well each algorithm performs. Explain why some algorithms perform differently on sorted, reversed, or random lists.
'''

'''
Include the results table here
     Scenario      |List Size |    Bubble Sort      |   Insertion Sort  |     Selection
    ------------------------------------------------------------------------------------------
                   |          |    Swaps, time      |    Swaps, time    |    Swaps, time
    ------------------------------------------------------------------------------------------

      Random       |   2000   | (1000811, 0.15415)  | (93656, 0.06191)  | (1975, 0.14332)
      Random       |   3000   | (2237040, 0.34899)  | (142826, 0.13708) | (2973, 0.33955)
      Random       |   4000   | (3936190, 0.63166)  | (192049, 0.24247) | (3952, 0.57534)
      Random       |   5000   | (6082999, 0.96647)  | (242575, 0.37732) | (4943, 0.90412)
      Random       |   6000   | (8869369, 1.39203)  | (292938, 0.53448) | (5945, 1.33082)
      Sorted       |   2000   | (0, 0.00014)        | (0, 0.05801)      | (0, 0.00012)
      Sorted       |   3000   | (0, 0.00017)        | (0, 0.12799)      | (0, 0.00018)
      Sorted       |   4000   | (0, 0.00017)        | (0, 0.22821)      | (0, 0.00024)
      Sorted       |   5000   | (0, 0.00021)        | (0, 0.35844)      | (0, 0.00030)
      Sorted       |   6000   | (0, 0.00025)        | (0, 0.51494)      | (0, 0.00035)
     Reverse       |   2000   | (1978875, 0.21419)  | (99640, 0.06146)  | (999, 0.09448)
     Reverse       |   3000   | (4453225, 0.48391)  | (147601, 0.13642) | (1497, 0.20459)
     Reverse       |   4000   | (7917977, 0.90137)  | (196531, 0.24251) | (1996, 0.36231)
     Reverse       |   5000   | (12372433, 1.36778) | (245714, 0.37164) | (2488, 0.57961)
     Reverse       |   6000   | (17816938, 1.96433) | (295966, 0.54141) | (2996, 0.81387)
 Move end to front |   2000   | (189985, 0.02170)   | (13285, 0.05894)  | (1981, 0.11946)
 Move end to front |   3000   | (427477, 0.04812)   | (17077, 0.13318)  | (2971, 0.26929)
 Move end to front |   4000   | (759856, 0.08604)   | (18996, 0.23361)  | (3969, 0.47976)
 Move end to front |   5000   | (1187068, 0.13513)  | (23742, 0.37234)  | (4945, 0.76075)
 Move end to front |   6000   | (1708950, 0.19609)  | (28475, 0.53397)  | (5914, 1.08615)
 Move front to end |   2000   | (189840, 0.09410)   | (9490, 0.05764)   | (1977, 0.11922)
 Move front to end |   3000   | (427344, 0.21427)   | (14374, 0.12860)  | (2968, 0.26553)
 Move front to end |   4000   | (759912, 0.38019)   | (19156, 0.23857)  | (3958, 0.49076)
 Move front to end |   5000   | (1187164, 0.61311)  | (23744, 0.36207)  | (4961, 0.75061)
 Move front to end |   6000   | (1708950, 0.86258)  | (28758, 0.53047)  | (5935, 1.09242)

=========================== Answers to part 3 =====================================

1. Performance Ranking by Scenario
Random Order: Insertion Sort was the fastest. Despite being O(n^2), it executes fewer total operations (swaps/shifts) compared to the others.

Sorted Order: Bubble Sort was fastest. Its early exit optimization allows it to confirm the list is sorted in O(n) time.

Reverse Order: Insertion Sort was fastest. In this worst-case O(n^2) scenario, its use of efficient shifts to place elements is quicker than Bubble Sort's numerous, slower pairwise swaps.

Move End to Front (Nearly Sorted): Bubble Sort was fastest. It quickly moves the single out-of-place element and then uses its early exit feature.

Move Front to End (Mostly Sorted): Insertion Sort was fastest. It efficiently shifts the misplaced front elements into their correct final positions.

2. Impact of Swaps on Efficiency and Time Complexity
The number of swaps directly dictates an algorithm's performance efficiency.

Bubble Sort and Insertion Sort have variable complexity (O(n) to O(n ^2)), directly tied to the number of swaps/shifts. Few swaps (sorted data) mean faster time because of the short circuit paths.

Selection Sort has a fixed O(n^2) complexity. Even though it performs the minimum number of swaps (≈n), its fundamental requirement to perform O(n^2) comparisons in every pass prevents it from ever achieving better performance.

3. Impact of Initial Data Order
The initial order is the main factor determining the run time for two of the three algorithms.

Selection Sort is not sensitive; its performance is always O(n^2) regardless of data order.

Bubble Sort and Insertion Sort are highly sensitive:

Sorted data is their best case (O(n)) because they require minimal effort (checks or small shifts).

Reverse-order data is their worst case (O(n^2)) because every single element is misplaced, demanding the maximum number of moves.
'''
