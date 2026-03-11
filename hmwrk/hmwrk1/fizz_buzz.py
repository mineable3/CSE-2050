###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################
def fizz_buzz(start: int, finish: int) -> None:
    """
    Prints all numbers between start and finish, replacing multiples of 3 with "fizz",
    multiples of 5 with "buzz", and multiples of both with "fizzbuzz"
    """
    # Changing the upper bound to be inclusive
    for i in range(start, finish + 1):
        if (i % 3 == 0 or contains_digit(3, i)) and (i % 5 == 0 or contains_digit(5, i)):
            print("fizzbuzz")
        elif i % 3 == 0 or contains_digit(3, i):
            print("fizz")
        elif i % 5 == 0 or contains_digit(5, i):
            print("buzz")
        else:
            print(i)

def contains_digit(digit: int, num: int) -> bool:
    """
    Checks if the digit is contained somewhere in the number, num
    """
    # Changing num to a string to iterate character by character
    for char in str(num):
        if char == str(digit):
            return True

    return False

if __name__ == "__main__":
    fizz_buzz(1, 15)

