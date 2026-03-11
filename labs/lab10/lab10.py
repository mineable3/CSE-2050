import typing

class Entry:
    def __init__(self, item: any, priority: int) -> None:
        self.item = item
        self.priority = priority

    def __lt__(self, other) -> bool:
        return self.priority < other.priority

    def __eq__(self, other) -> bool:
        return self.priority == other.priority and self.item == other.item

class PQ_UL:
    def __init__(self):
        self._len = 0
        self.data = list()

    def __len__(self) -> int:
        return self._len

    def insert(self, item: any, priority: int) -> None:
        """ Adds item with the given priority to the priority queue """
        self._len += 1
        self.data.append(Entry(item, priority))

    def find_min(self) -> Entry:
        """ Returns the Entry with the lowest priority """
        min = self.data[0]

        for entry in self.data:
            if entry < min:
                min = entry

        return min

    def remove_min(self) -> Entry:
        """ Removes and returns the Entry with the lowest priority """
        min = self.find_min()
        self.data.remove(min)
        return min


class PQ_OL:
    def __init__(self):
        self._len = 0
        self.data = list()

    def __len__(self) -> int:
        return self._len

    def insert(self, item: any, priority: int) -> None:
        """ Adds item with the given priority to the priority queue """
        self._len += 1
        self.data.append(Entry(item, priority))
        self.data.sort()

    def find_min(self) -> Entry:
        """ Returns the Entry with the lowest priority """
        return self.data[0]

    def remove_min(self) -> Entry:
        """ Removes and returns the Entry with the lowest priority """
        min = self.find_min()
        self.data.remove(min)
        return min
