from typing import Any, Optional, Iterable

class Node:

    def __init__(self, item: Any, link: Optional['Node']=None) -> None:
        """
        Args:
            item (Any): The data stored by this node. Can be any type
            link (Node | None): The next node this node points to
        """
        self.item = item
        self.link = link

    def __repr__(self) -> str:
        """
        Returns:
            A string representation of the object
        """
        return f"Node({self.item})"

class LinkedList:

    def __init__(self, items: Optional[Iterable[Any]]=None) -> None:
        """
        Args:
            items (Optional[Iterable[Any]]): Starting values for this linked list. Will default to None
        """
        self._head = None
        self._tail = None
        self._len = 0

        # Adding the starting values
        if items is not None:
            for val in items:
                self.add_last(val)

    def __len__(self) -> int:
        """
        Returns:
            The current length of the linked list. Runs in O(1) time because it keeps track of its length
            during each push/pop operation
        """
        return self._len

    def hard_len(self) -> int:
        count = 0
        node = self._head

        while node is not None:
            node = node.link
            count += 1

        return count

    def get_head(self) -> Any | None:
        """
        Returns:
            The first item in the list. None if the list is empty
        """
        if self._head is not None:
            return self._head.item
        else:
            return None

    def get_tail(self) -> Any | None:
        """
        Returns:
            The last item in the list. None if the list is empty
        """
        if self._tail is not None:
            return self._tail.item
        else:
            return None

    def add_last(self, item: Any) -> None:
        """
        Args:
            item (Any): A piece of data to be added as a node to the end of the list
        """
        self._len += 1

        if self._head is None and self._tail is None:
            # if the list is empty
            self._head = Node(item)
            self._tail = self._head
        else:
            self._tail.link = Node(item)
            self._tail = self._tail.link

    def add_first(self, item: Any) -> None:
        """
        Args:
            item (Any): A piece of data to be added as a node to the end of the list
        """
        self._len += 1

        if self._head is None and self._tail is None:
            # if the list is empty
            self._head = Node(item)
            self._tail = self._head
        else:
            self._head = Node(item, self._head)

    def remove_last(self) -> Any:
        """
        Removes the last node in the list

        Returns:
            The item in the node that was removed
        """
        self._len -= 1

        if self._tail is None:
            # throw an error if removing from an empty list
            raise RuntimeError
        elif self._len == 0:
            # removing the only node in the list
            only_node = self._head
            self._tail = None
            self._head = None
            return only_node.item
        else:
            current_node = self._head

            # finding the second to last node
            while current_node.link != self._tail:
                current_node = current_node.link

            removed = current_node.link.item

            self._tail = current_node
            self._tail.link = None

            return removed

    def remove_first(self) -> Any:
        """
        Removes the first node in the list

        Returns:
            The item in the node that was removed
        """
        self._len -= 1

        if self._head is None:
            raise RuntimeError
        else:
            removed_node = self._head
            self._head = removed_node.link

            if self._len == 0:
                self._tail = None

            return removed_node.item

