import random

def quick_sort(l, left, right):
    """
    Quick sort algorithm

    Args:
        l (list): the list that will be sorted
        left (int): The starting index of the sub list to sort
        right (int): The ending index of the sub list to sort
    """
    # Base case of one element
    if right - left <= 1:
        return None

    # indices
    pivot = right - 1
    i = left
    j = pivot - 1

    # While there are still values we haven't checked
    while i < j:
        # Finding an i and j index to swap
        while l[i] < l[pivot]:
            i += 1
        while l[j] >= l[pivot] and i < j:
            j -= 1

        # Swapping the two elements to their correct sides
        if i < j:
            l[i], l[j] = l[j], l[i]


    # Swapping the pivot if necessary
    if l[i] >= l[pivot]:
        l[i], l[pivot] = l[pivot], l[i]
        pivot = i
        
    # Divide and conquer
    quick_sort(l, left, pivot)
    quick_sort(l, pivot+1, right)

def merge_sort(l: list):
    """ Merge sort algorithm on list l """

    # Base case
    if len(l) == 1:
        return l

    # Divide
    middle = len(l) // 2
    l1 = merge_sort(l[:middle])
    l2 = merge_sort(l[middle:])

    # Merge
    i = 0
    j = 0
    sorted_list = []
    while i < len(l1) and j < len(l2):
        if l1[i] < l2[j]:
            sorted_list.append(l1[i])
            i += 1
        else:
            sorted_list.append(l2[j])
            j += 1

    # Appending the last of which ever list still has elements
    sorted_list[i+j:] = l1[i:] + l2[j:]

    return sorted_list

if __name__ == "__main__":
    data = [random.randint(1, 100) for _ in range(12)]
    #data = [9,1,2,7,3,6,5,4,8]
    #data = [1,2,3,4,5,6,7,8,9]
    #data = [80, 64, 24, 84, 63, 43, 91, 40, 16, 77]
    #data = [79, 27, 52, 97, 43, 81, 16, 15]
    print("Original data:", data)
    print()
    
    mine = merge_sort(data)
    print()

    print("Our sort:\t", mine)
    data.sort()
    print("python's sort:\t", data)
    
    for _ in range(500):
        data = [random.randint(1, 100) for _ in range(random.randint(50, 100))]
        our_try = merge_sort(data)

        data.sort()

        assert(our_try == data)
    print("Testing status: GOOD")

