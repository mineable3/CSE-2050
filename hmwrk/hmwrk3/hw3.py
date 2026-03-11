import random
import time

def generate_lists(size):
    """
    Args:
        size (int): The number of elements the two lists should have

    Returns:
        A tuple holding two lists of size 'size'
    """
    list1 = random.sample(range(size*2), size)
    list2 = random.sample(range(size*2), size)

    return (list1, list2)

def find_common(list1, list2):
    """
    Args:
        list1 (List): A list of numbers
        list2 (List): A list of numbers

    Returns:
        The number of common numbers between the two lists
    """
    count = 0

    for val1 in list1:
        for val2 in list2:
            if val1 == val2:
                count += 1

    return count

def find_common_efficient(list1, list2):
    """
    Uses Python's built in collections for more efficient searching/comparison

    Args:
        list1 (List): A list of numbers
        list2 (List): A list of numbers

    Returns:
        The number of common numbers between the two lists
    """
                                # Costs:
    unique_values = set()       # 1
    all_values = list()         # 1

    for val in list1:           # n*
        unique_values.add(val)  # 1
        all_values.append(val)  # 1

    for val in list2:           # n*
        unique_values.add(val)  # 1
        all_values.append(val)  # 1

    return len(all_values) - len(unique_values) # 2

# A bonus algorithm for you!
def find_common_efficient2(list1, list2):
    """
    Uses Python's built in collections for more efficient searching/comparison

    Args:
        list1 (List): A list of numbers
        list2 (List): A list of numbers

    Returns:
        The number of common numbers between the two lists
    """
    all_values = dict()     # 1
    count = 0               # 1

    for val in list1:       # n*
        all_values[val] = 0 # 1

    for val in list2:       # n*
        try:
            all_values[val] # 1
            count += 1      # 1
        except KeyError:
            continue

    return count

def measure_time(power=4):
    """
    Tests the different ways of finding common items and prints the results of the testing

    Args:
        power (int): The upper bound power of ten to test
    """
    
    print("List Size    find_common Time (s)    find_common_efficient Time (s)  find_common_efficient2 (s)")
    print("-----------------------------------------------------------------------------------------------")

    for i in range(1,power):
        list_size = 10**i

        start = time.perf_counter()
        a, b = generate_lists(list_size)
        find_common(a, b)
        end = time.perf_counter()

        time1 = end - start

        start = time.perf_counter()
        a, b = generate_lists(list_size)
        find_common_efficient(a, b)
        end = time.perf_counter()

        time2 = end - start

        start = time.perf_counter()
        a, b = generate_lists(list_size)
        find_common_efficient2(a, b)
        end = time.perf_counter()

        time3 = end - start

        time1 = 0
        print(f"{list_size}\t\t{time1}\t\t{time2}   \t\t{time3}")

measure_time()
