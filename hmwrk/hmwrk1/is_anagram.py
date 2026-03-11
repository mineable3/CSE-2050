import count_letters as cl

def is_anagram(word1: str, word2: str) -> bool:
    """
    Returns whether or not the two words are anagrams of each other using the count_letters function
    """
    return cl.count_letters(word1) == cl.count_letters(word2)

if __name__ == "__main__":
    print(is_anagram("meat", "team"))
    print(is_anagram("meatt", "team"))
    print(is_anagram("meat", "tteam"))
    print(is_anagram("met", "team"))
    print(is_anagram("", "team"))
    print(is_anagram("meat", ""))
