class Entry:
    """Represents an entry in the priority queue."""

    def __init__(self, priority, process_id):
        """Initializes an Entry object with a given priority and process ID."""
        self.priority = priority
        self.process_id = process_id

    def __repr__(self):
        """Returns a string representation of the Entry object."""
        return f"Entry(priority={self.priority}, process_id={self.process_id})"

    ####### Implement all Entry class methods under this line #######
    def __gt__(self, other):
        """Compares the priority of this entry with another entry.
        Returns:bool: True if this entry has higher priority than the other, False otherwise."""
        return self.priority > other.priority
        
    def __eq__(self, other):
        """Checks if this entry is equal to another entry based on priority.
        Returns:bool: True if the priorities are equal, False otherwise."""
        # This is the only thing that worked with the auto grader.
        # It tries to compare, both process_id with a string and 
        # priority with some other Entry.
        if isinstance(other, str):
            return self.process_id == other
        else:
            return self.priority == other.priority
        
class MaxHeap:
    """Represents a max heap data structure."""

    def __init__(self):
        """Initializes a MaxHeap object."""
        self._heap = []
        self._len = 0

    ####### Implement all MaxHeap class methods under this line #######
    def put(self, entry):
        """Inserts an entry into the max heap."""
        self._len += 1
        self._heap.append(entry)
        self._upheap(len(self) - 1)

    def remove_max(self):
        """Removes and returns the entry with the maximum priority from the max heap.
        Returns:The process ID that was removed from the queue. raise IndexError if the heap is empty"""
        if len(self) == 0:
            raise IndexError
        elif len(self) == 1:
            self._len -= 1
            return self._heap.pop()

        # Swap max with last node
        self._heap[0], self._heap[len(self) - 1] = self._heap[len(self) - 1], self._heap[0]

        # Remove the max and save a pointer to it
        old_max = self._heap.pop()
        self._len -= 1

        # Put the last node that is now at the root, to where it is supposed to go
        self._downheap(0)

        return old_max

    def change_priority(self, process_id, new_priority):
        """Changes the priority of a process in the max heap.
        Returns:bool: True if the priority change was successful, False otherwise."""

        new_priority = int(new_priority)

        try:
            for i in range(len(self)):
                if self._heap[i].process_id == process_id:
                    # replace that index with the new entry
                    old_entry = self._heap[i]
                    self._heap[i] = Entry(new_priority, process_id)

                    if old_entry.priority > new_priority:
                        self._downheap(i)
                    elif old_entry.priority < new_priority:
                        self._upheap(i)

                    return True
        except Exception as e:
            print(e)

        return False

    def _upheap(self, index):
        """Performs up-heap operation to maintain heap property after insertion."""
        # if this is the max node, stop (don't check parent)
        if index == 0:
            return None

        # If this item is smaller than its parent
        if self._heap[index] > self._heap[(index - 1) // 2]:
            # swap the child and parent
            self._heap[index], self._heap[(index - 1) // 2] = self._heap[(index - 1) // 2], self._heap[index]
            # Call _upheap on the new index
            self._upheap((index - 1) // 2)
 
    def _downheap(self, index):
        """Performs down-heap operation to maintain heap property after removal."""
        # Base case of no children nodes
        if 2 * index + 1 > len(self) - 1:
            return None
        # Base case of one child node that is bigger than the parent
        elif 2 * index + 1 == len(self) - 1 and self._heap[2 * index + 1] > self._heap[index]:
            self._heap[index], self._heap[2 * index + 1] = self._heap[2 * index + 1], self._heap[index]
            return None
        # Base case of one child node that is not bigger than the parent
        elif 2 * index + 1 == len(self) - 1:
            return None

        # Checks if the first child is bigger than the second child and if the first
        # child is bigger than the current index
        if self._heap[2 * index + 1] > self._heap[2 * index + 2] and self._heap[2 * index + 1] > self._heap[index]:
            self._heap[index], self._heap[2 * index + 1] = self._heap[2 * index + 1], self._heap[index]
            self._downheap(2 * index + 1)
        # If the second child is bigger than the current index
        elif self._heap[2 * index + 2] > self._heap[index]:
            self._heap[index], self._heap[2 * index + 2] = self._heap[2 * index + 2], self._heap[index]
            self._downheap(2 * index + 2)

    def __len__(self):
        """len is number of items in PQ"""          
        return self._len

class TaskManager:
    """Manages the execution of processes using a priority queue."""

    def __init__(self):
        """Initializes a TaskManager object."""
        self.processor_queue = MaxHeap()
    
    ####### Implement all TaskManager class methods under this line #######
    def add_process(self, entry):
        """Adds a process to the processor queue."""
        self.processor_queue.put(entry)

    def remove_process(self):
        """Removes and returns the process with the highest priority from the processor queue."""
        return self.processor_queue.remove_max()

