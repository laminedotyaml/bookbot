from stats import get_num_words
from stats import get_num_of_a_word
from stats import charts_dict_to_sorted_list
import sys

def get_book_text(file_path:str) -> str:
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def print_report(book_path:str, word_count:int, sorted_list:list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for word in sorted_list:
        if word[0].isalpha():
            print(f"{(word)[0]}: {(word)[1]}")

    print("============= END ===============")


def main():
    if len(sys.argv) >= 2:
        print_report(sys.argv[1], get_num_words(get_book_text(sys.argv[1])), charts_dict_to_sorted_list(get_num_of_a_word(get_book_text(sys.argv[1]))))
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
main()
