import random

def solve_puzzle(puzzle: list) -> bool: # Make sure to add input parameters here
    """Returns True(False) if a given board is (is not) solveable"""
    return memo_solve_puzzle(puzzle, set(), 0)

def memo_solve_puzzle(puzzle: list, visited_indices: set, index: int) -> bool:
    """
    Returns True(False) if a given board is (is not) solveable
    
    Uses memoization and recursive calls to solve this problem

    Args:
        puzzle (list): The list of tiles in this puzzle
        visited_indices (set): A set of indices that we have already seen
        index (int): The current index to check
    """
    # Base case
    if index == len(puzzle) - 1:
        return True
    elif index in visited_indices:
        return False

    # Adding this index to visited_indices because we know its not the solution
    visited_indices.add(index)

    cw_index = (index + puzzle[index]) % len(puzzle)
    ccw_index = (index - puzzle[index]) % len(puzzle)

    # Advancing to the next index
    return memo_solve_puzzle(puzzle, visited_indices, cw_index) or memo_solve_puzzle(puzzle, visited_indices, ccw_index)

# This is not part of the lab, this is just for personal education
def create_board_game(solveable: bool) -> list:
    length = random.randint(3, 10)
    print("length:", length)

    if solveable:
        steps_to_solve = random.randint(2, length)

        step = length
        steps_left = steps_to_solve
        current_pos = 0

        key = list()

        for i in range(steps_to_solve):
            print("curr", current_pos)
            step = random.randint(1, length - current_pos - 1)

            #while length - step < steps_left and steps_left != 1:
            #    step = random.randint(1, length - current_pos)

            current_pos += step
            key.append(step)

        print("key", key)
        output = list()
        current_pos = 0
        j = 0

        for i in range(length - 1):
            print("i", i)
            if i == current_pos and i != length - 2:
                output.append(key[j])
                current_pos += key[j]
                j += 1
            else:
                output.append(0)

            print("output", output)

        return output

    else:
        return [1,1,1,1,2,0]


if __name__ == "__main__":
    game = create_board_game(True)
    print("game:", game)
    assert(solve_puzzle(game))
    game = create_board_game(False)
    #assert(not solve_puzzle(game))
