from stats import get_book_contents, get_number_of_words



def main():
    text = get_book_contents("books/frankenstein.txt")
    quantity = get_number_of_words(text)
    print(f'Found {quantity} total words')

main()
