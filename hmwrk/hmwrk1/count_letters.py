import string

def count_letters(data: str) -> dict:
    """
    Counts the number of times each letter appears in the input string and stores
    the data into a dictionary. The letter is the key and the value is the number of occurences
    """

    letters = dict()
    data = data.lower()

    for char in data:
        # Only checking for ascii characters, ignores everything else
        if char in string.ascii_lowercase:
            try:
                letters[char] += 1
            except KeyError:
                letters[char] = 1
    return letters

if __name__ == "__main__":
    with open("C:/Users/emmet/Documents/classes/CSE 2050/hmwrk/starter/starter/frost.txt", "r") as file:
        frost = file.read()

    file.close()

    print(count_letters(frost))

