from linkedlist import Node, LinkedList # get linkedlist.py from lab
from typing import Any, Optional, Iterable
 
# Create the classes for this assignment below.
class ReversableLinkedList(LinkedList):

    def reverse(self) -> None:
        """
        Reverse all of the elements in this linked list in O(n) time
        """
        # Set up for the sliding window
        last_node = None
        current_node = self._head
        link_node = current_node.link

        while current_node is not None:
            # Make the node point the other way
            current_node.link = last_node

            # move the sliding window forward by one
            last_node = current_node
            current_node = link_node
            # It will be none on the last node
            if current_node is not None:
                link_node = current_node.link

        # swapping head and tail
        temp = self._head
        self._head = self._tail
        self._tail = temp

class SortedLinkedList(LinkedList):

    def add_first(self, item) -> None:
        """
        Raises:
            NotImplementedError: This method is not allowed with a sorted list
        """
        raise NotImplementedError(f"Use add_sorted({item}) instead")

    def add_last(self, item) -> None:
        """
        Raises:
            NotImplementedError: This method is not allowed with a sorted list
        """
        raise NotImplementedError(f"Use add_sorted({item}) instead")

    def add_sorted(self, item) -> None:
        """
        Adds item into the sorted list in order

        Args:
            item (Any): The item to add to the linked list. Must implement __lt__()
        """
        self._len += 1

        # Adding the first node in the list
        if self._head is None:
            self._head = Node(item, None)
            self._tail = self._head
            return None

        prev_node = None
        current_node = self._head

        # if item is the smallest in the whole list
        if item <= self._head.item:
            self._head = Node(item, current_node)
            return None

        # finding the location to insert item
        while current_node is not None and current_node.item < item:
            prev_node = current_node
            current_node = current_node.link

        # if we are adding to the end of the list
        if current_node is None:
            new_node = Node(item)
            prev_node.link = new_node
            self._tail = new_node
        else:
            new_node = Node(item, current_node)
            prev_node.link = new_node

class UniqueLinkedList(LinkedList):

    def remove_dups(self) -> dict: 
        """
        Removes all the duplicate items from this list

        Returns:
            A dictionary with each key being an item, and value being the number of 
            times this item was a duplicate in the list. A value of zero means the item
            only occurred one time.
        """
        dups_data = dict()

        current_node = None
        next_node = self._head

        while next_node is not None:
            is_dup = False

            # if we've seen this item before
            if next_node.item in dups_data:
                dups_data[next_node.item] += 1
                is_dup = True
            else:
                dups_data[next_node.item] = 0

            if is_dup:
                if next_node is self._tail:
                    current_node.link = None
                    next_node = None
                    self._tail = current_node
                else:
                    current_node.link = next_node.link
                    next_node = next_node.link

                self._len -= 1
            else:
                current_node = next_node
                next_node = next_node.link

        return dups_data

