# See assignment for class attributes.
# Remember to include docstrings.
# Start with unittests

class LocalRecord:
    def __init__(self, pos, max=None, min=None, precision = 0):
        """
        Args:
            pos (tuple): The latitude and longitude of this record in the form (lat, long)
            max (float): The max temperature, None by default
            min (float): The min temperature, None by default
            precision (int): The decimal precision of position, 0 by default
        """
        self.pos = (round(pos[0], precision), round(pos[1], precision))
        self.max = max
        self.min = min

    def add_report(self, temp):
        """
        Args:
            temp (float): Adds this temperature to the local record
        """
        # Sets them the same for the first temp reported
        if self.max is None and self.min is None:
            self.max = temp
            self.min = temp
        elif temp > self.max:
            self.max = temp
        elif temp < self.min:
            self.min = temp


    def __eq__(self, other):
        """ Compares pos of other to self.pos """
        return self.pos == other.pos

    def __hash__(self): 
        """ Returns the hash of this record's position """
        return hash(self.pos)

    def __repr__(self):
        return f"Record(pos={self.pos}, max={self.max}, min={self.min}"

class RecordsMap:
    def __init__(self):
        """ Initializes a new RecordsMap, default table size is set to 100 """
        self._len = 0
        self._table_size = 100
        self.records = [list() for _ in range(self._table_size)]

    def __len__(self):
        """ Returns the number of reports """
        return self._len

    def add_report(self, pos, temp):
        """
        Adds the temperature to the record map

        Args:
            pos (tuple): The position of the record in the form (lat, long)
            temp (float): The temperature recorded
        """
        self._len += 1

        # Rehashes if the load factor is too high
        if self._len / self._table_size > 0.75:
            self._rehash()

        if not pos in self:
            self[pos] = temp
        else:
            # Finds the correct record through separate chaining
            for record in self.records[self._hash_function(pos)]:
                if hash(record) == hash(LocalRecord(pos)):
                    record.add_report(temp)

    def __getitem__(self, pos):
        """
        Args:
            pos (tuple): The (lat, long) of the wanted local record

        Returns:
            A tuple with the (min, max)

        Raises:
            KeyError: If the desired record does not exist
        """
        # Finds the correct record through separate chaining
        for record in self.records[self._hash_function(pos)]:
            if hash(record) == hash(LocalRecord(pos)):
                return (record.min, record.max)
        
        raise KeyError

    def __setitem__(self, pos, temp):
        """
        Args:
            pos (Any): The key for this dictionary
            temp (Any): The value to store
        """
        self.records[self._hash_function(pos)].append(LocalRecord(pos, temp, temp))
  
    def __contains__(self, pos):
        """
        Args:
            pos (tuple): A position in the form (lat, long)

        Returns:
            If this record map contains a record at pos
        """
        for record in self.records[self._hash_function(pos)]:
            if hash(record) == hash(LocalRecord(pos)):
                return True

        return False

    def _hash_function(self, pos):
        """
        Args:
            pos (tuple): A position in the form (lat, long)

        Returns:
            The hash of pos mod by the current table size
        """
        return hash(LocalRecord(pos)) % self._table_size

    def _rehash(self):
        """ Rehash the table to have twice number of buckets """
        self._table_size = self._table_size * 2

        # Makes a new list of buckets
        new_table = [list() for _ in range(self._table_size)]

        # Adds each record from its current bucket its new bucket
        for sub_list in self.records:
            for record in sub_list:
                new_table[self._hash_function(record.pos)].append(record)

        # Changes the RecordMap to point to the new list of buckets
        self.records = new_table

if __name__ == "__main__":
    pass

