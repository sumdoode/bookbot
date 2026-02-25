def get_book_contents(path_to_file):
    with open(path_to_file) as f:
        filecontents = f.read()
    return filecontents

def get_number_of_words(booktext):
    words = booktext.split()
    return len(words)

