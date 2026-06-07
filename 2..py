def search_dictionary(dictionary: list, word: str) -> str:
    left = 0
    right = len(dictionary) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_word = dictionary[mid][0]

        if mid_word == word:
            return dictionary[mid][1]
        elif word < mid_word:
            right = mid - 1
        else:
            left = mid + 1

    return "Word not found"


dictionary = [
    ("apple", "a fruit"),
    ("book", "something to read"),
    ("cat", "an animal"),
    ("dog", "another animal")
]

word = input("Enter word: ")

result = search_dictionary(dictionary, word)

print(result)
