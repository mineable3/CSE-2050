import random

class Node: 
    """
    A class to represent a node in the tree.
    """
    def __init__(self, word: str, meaning: str) -> None:
        self.word = word
        self.meaning = meaning
        self.left = None
        self.right = None
        self.height = 0

    def add(self, word: str, meaning: str) -> None:
        """ Adds word and meaning as nodes to the tree.
        If word already exists, meaning is updated """
        # updating meaning
        if word == self.word:
            self.meaning = meaning
        # Add to the left subtree
        elif word < self.word:
            if self.left:
                self.left.add(word, meaning)
            else:
                self.left = Node(word, meaning)
        # Add to the right subtree
        else:
            if self.right:
                self.right.add(word, meaning)
            else:
                self.right = Node(word, meaning)

    def _update_height(self):
        """ Updates the height of this node and all nodes in its sub-tree """
        # A node with no children has height of zero
        height = 1
        
        if self.left:
            self.left._update_height()
            height = max(height, self.left.height+1)

        if self.right:
            self.right._update_height()
            height = max(height, self.right.height+1)

        self.height = height

    def search(self, word: str) -> str:
        """
        Search for a word in the tree and return its meaning.
        
        Args:
            word (str): The word to search for.
        
        Returns:
            str: The meaning of the word if found, else return None'
        """
        if self.word == word:
            return self.meaning
        elif word < self.word and self.left:
            return self.left.search(word)
        elif self.right:
            return self.right.search(word)
        else:
           return None 

    def in_order(self):
        """Generator based iteration. We can return items as soon as we find them,
        and the recursive stack we've built stays in memory until the next call
        due to the `yield` keyword.
        """
        if self.left is not None: yield from self.left.in_order()   # recursively go left
        yield self                                                  # return this key
        if self.right is not None: yield from self.right.in_order() # recursively go right

    def balance(self) -> int:
        if self.left is not None and self.right is not None:
            return self.right.height - self.left.height
        elif self.left:
            return -self.left.height
        elif self.right:
            return self.right.height
        else:
            return 0

    def balance_node(self):
        # Balance the sub-trees first
        if self.left:
            self.left = self.left.balance_node()
        if self.right:
            self.right = self.right.balance_node()

        bal = self.balance()
        new_root = None
        #print("bal:", bal)

        if bal == -2:
            #print("Balancing")
            if self.left.balance() > 0:
                self.left = self.left._left_rotation()
            new_root = self._right_rotation()
        elif bal == 2:
            #print("Balancing")
            if self.right.balance() < 0:
                self.right = self.right._right_rotation()
            new_root = self._left_rotation()
        else:
            return self

        #self._update_height()

        return new_root

    def _right_rotation(self):
        """ Performs a right rotation """
        new_root = self.left

        self.left = new_root.right
        new_root.right = self

        return new_root

    def _left_rotation(self):
        """ Performs a left rotation """
        new_root = self.right

        self.right = new_root.left
        new_root.left = self

        return new_root

    def __repr__(self) -> str:
        return f"{self.word}(left:{self.left},right:{self.right})"

class DictionaryBST:
    """
    A class to represent a dictionary using self-balancing trees.
    
    Methods:
        insert(word, meaning): Insert a word and its meaning into the dictionary.
        search(word): Search for a word in the dictionary and return its meaning.
        print_alphabetical(): Return all dictionary entries in alphabetical order.
    """
    def __init__(self, entries: dict[str, str] | None = None) -> None:
        """
        Parameters:
        entries (dict[str, str] | None, optional): A dictionary with string words and meanings.
                                                  Defaults to None if not provided.
        """
        self.root = None

        if entries is not None:
            for word, meaning in entries.items():
                self.insert(word, meaning)

    def insert(self, word: str, meaning: str) -> None:
        """
        Insert a word and its meaning into the tree. If inserting a duplicate word updates the meaning.
        
        Args:
            word (str): The word to insert.
            meaning (str): The meaning of the word.
        """
        if self.root is None:
            self.root = Node(word, meaning)
        else:
            self.root.add(word, meaning)
            self.root._update_height()
            self.balance_tree()

    def search(self, word: str) -> str:
        """
        Search for a word in the tree and return its meaning.
        
        Args:
            word (str): The word to search for.
        
        Returns:
            str: The meaning of the word if found, else return None'
        """
        if self.root is not None:
            return self.root.search(word)
        else:
            return None

    def print_alphabetical(self) -> list:
        """
        Retrieve all dictionary entries in alphabetical order.
        
        Returns:
            list of tuple: List of tuples, each containing (word, meaning).
        """
        output = list()

        for item in self.in_order():
            item = (item.word, item.meaning)
            output.append(item)

        return output

    # Feel free to implement other helper and private methods

    def in_order(self):
        yield from self.root.in_order()

    def balance_tree(self) -> None:
        self.root = self.root.balance_node()

if __name__ == "__main__":
    dictionary = DictionaryBST()
    #dictionary.insert("banana", "A yellow tropical fruit.")
    #dictionary.insert("apple", "A fruit that grows on trees.")
    #dictionary.insert("cherry", "A small, round, red fruit.") 
    #dictionary.insert("grape", "A small, round, purple fruit.")
    #dictionary.insert("coconut", "A hairy, round, hard, tropical nut.")

    #for _ in range(1000):
    #    word = ""
    #    for _ in range(10):
    #        # Adds a random character from the lowercase ASCII range
    #        word += chr(random.randint(97, 122))

    #    meaning = ""
    #    for _ in range(20):
    #        # Adds a random character from the lowercase ASCII range
    #        meaning += chr(random.randint(97, 122))

    #    dictionary.insert(word, meaning)

    heights = set()

    for i in range(10):
        dictionary.insert(i, i)
        #print("", i, end=',')

        print(dictionary.root)

        if not dictionary.root.height in heights:
            heights.add(dictionary.root.height)
            print("height:", dictionary.root.height)
            #print("balance:", dictionary.root.balance())

        print()

    print(dictionary.print_alphabetical())
    #print(dictionary.print_alphabetical())
