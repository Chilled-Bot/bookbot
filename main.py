import sys
from stats import count_words, count_chars, sort_chars_count 

def get_book_text(filepath):
    with open(filepath) as f:
        file_content= f.read()
    return file_content

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        path_to_file = sys.argv[1]
        num_words= count_words(get_book_text(path_to_file))
        chars_dict= count_chars(get_book_text(path_to_file))
        sorted_list= sort_chars_count(chars_dict)

        print("============ BOOKBOT ============")
        print("Analyzing book found at books/frankenstein.txt...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for i in sorted_list:
            print(f"{i["char"]}: {i["num"]}")
        print("============= END ===============")

main()