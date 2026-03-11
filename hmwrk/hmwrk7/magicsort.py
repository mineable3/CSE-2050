import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):
    """Enumeration for tracking which case we want to use in magicsort"""
    GENERAL = 0
    SORTED = 1
    CONSTANT_INVERSIONS = 2
    REVERSE_SORTED = 3

def linear_scan(L):
    """ Counts the number of out of order pairs in L and returns the magic case for this list """
    count = 0

    for i in range(len(L) - 1):
        if L[i] > L[i+1]:
            count +=1

    if count == 0:
        return MagicCase.SORTED
    elif count == len(L) - 1:
        return MagicCase.REVERSE_SORTED
    elif count <= INVERSION_BOUND:
        return MagicCase.CONSTANT_INVERSIONS
    else:
        return MagicCase.GENERAL

def reverse_list(L, alg_set=None):
    """ Reverses the list L """
    # Here is something clever with slicing
    L[:] = L[::-1]

def magic_insertionsort(L, left, right, alg_set=None):
    """
    Performs insertion sort on L

    Args:
        L (list): The list to sort
        left (int): The left bound of the sub list
        right (int): The right bound of the sub list
        alg_set (set): A set containing all the algorithms used
    """
    idx = left

    # Go until the end of the list
    while idx != right:

        curr_idx = idx

        # Bubble the element to the correct spot
        while L[curr_idx] < L[curr_idx - 1] and curr_idx > left:
            L[curr_idx],  L[curr_idx - 1] = L[curr_idx - 1], L[curr_idx]
            curr_idx -= 1

        idx += 1

def magic_mergesort(L, left, right, alg_set=None):
    """
    Performs merge sort on L and transitions to insertion
    sort when sub lists are less than 20 elements

    Args:
        L (list): The list to sort
        left (int): The left bound of the sub list
        right (int): The right bound of the sub list
        alg_set (set): A set containing all the algorithms used

    Returns:
        A slice containing the sorted sub list from left to right
    """
    if alg_set is None:
        alg_set = set()

    # Base case: When less than 20 elements, use insertion sort and return
    if right - left < 20:
        alg_set.add(magic_insertionsort.__name__)
        magic_insertionsort(L, left, right, alg_set)
        return L[left:right]

    # Divide
    middle = (left + right) // 2
    left_list = magic_mergesort(L, left, middle, alg_set)
    right_list = magic_mergesort(L, middle, right, alg_set)

    # Combining the two lists
    i = 0
    j = 0
    output = list()
    while i < len(left_list) and j < len(right_list):
        if left_list[i] < right_list[j]:
            output.append(left_list[i])
            i += 1
        else:
            output.append(right_list[j])
            j += 1

    output[i+j:] = left_list[i:] + right_list[j:]

    # Writing to the original list
    L[left:right] = output[:]

    return output

def magic_quicksort(L, left, right, depth=0, alg_set=None):
    """
    Performs quick sort on L and transitions to insertion
    sort when sub lists are less than 20 elements.

    If the sort gets a depth greater than 3 * (log2(len(L)) + 1)
    it transitions to magic merge sort to avoid the O(n^2) worst
    case of quick sort.

    Args:
        L (list): The list to sort
        left (int): The left bound of the sub list
        right (int): The right bound of the sub list
        depth (int): The current depth of the algorithm
        alg_set (set): A set containing all the algorithms used
    """
    if alg_set is None:
        alg_set = set()

    # if the sublist is less than 20 elements, use insertion sort because
    # at this size, O(n^2) out performs O(nlogn) algorithms
    if right - left < 20:
        alg_set.add(magic_insertionsort.__name__)
        magic_insertionsort(L, left, right, alg_set)
        return None

    # If we have too many bad pivots switch to merge sort
    if depth > 3.0 * math.log2(len(L)) + 3.0:
        alg_set.add(magic_mergesort.__name__)
        magic_mergesort(L, left, right, alg_set)
        return None

    pivot = right - 1

    i = left
    j = pivot - 1
    while i < j:
        # Finding elements to switch
        while L[i] < L[pivot]:
            i += 1
        while L[j] >= L[pivot] and i < j:
            j -= 1

        # putting elements on the correct side of the sublist
        if L[i] > L[pivot] and L[j] <= L[pivot]:
            L[i], L[j] = L[j], L[i]

    # Switching the pivot to it's sorted place
    if L[i] >= L[pivot]:
        L[i], L[pivot] = L[pivot], L[i]
        pivot = i

    # Divide and conquer
    magic_quicksort(L, left, pivot, depth+1, alg_set)
    magic_quicksort(L, pivot+1, right, depth+1, alg_set)

def magicsort(L):
    """
    Performs a hybrid sorting algorithm called magic sort

    Args:
        L (list): The list to be sorted

    Returns:
        All of the sub algorithms that were used to sort that specific list
    """
    alg_set = set()

    match linear_scan(L):
        case MagicCase.GENERAL:
            # Nothing special, use magic quick sort
            alg_set.add(magic_quicksort.__name__)
            magic_quicksort(L, 0, len(L), 0, alg_set)
        case MagicCase.SORTED:
            # Already sorted so just pass
            pass
        case MagicCase.CONSTANT_INVERSIONS:
            # There is only a couple unsorted elements, so just use insertion sort
            alg_set.add(magic_insertionsort.__name__)
            magic_insertionsort(L, 0, len(L), alg_set)
        case MagicCase.REVERSE_SORTED:
            # The list is reverse sorted, so just reverse the list
            alg_set.add(reverse_list.__name__)
            reverse_list(L, alg_set)

    return alg_set
