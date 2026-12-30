def get_num_words(book_text:str) -> int:
    words = book_text.split()
    return len(words)

def get_num_of_a_word(book_text:str) -> dict[str, int]:
    word_count ={}
    for word in book_text.lower():
        if word not in word_count:
            word_count[word] = 1
        elif word in word_count:
            word_count[word] += 1
    return word_count

def sort_on(word:tuple[str, int]) -> int:
    return word[1]

def charts_dict_to_sorted_list(word:dict[str, int]) -> list:
    empty_list = []

    for w in word:
        empty_list.append((w, word[w]))
    sorted_list = sorted(empty_list, reverse=True, key=sort_on)
    return sorted_list
