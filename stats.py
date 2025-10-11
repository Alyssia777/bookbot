def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
def get_num_words(path_to_file):
    return len(get_book_text(path_to_file).split())
def char_count(path_to_file):
    book_string = get_book_text(path_to_file).lower()
    char_dict = {}
    for char in book_string:
        if char.isalpha():
            if char in char_dict:
                char_dict[char] += 1
            else:
                char_dict[char] = 1
    return char_dict
def char_report(path_to_file):
    dict_list = []
    char_dict = char_count(path_to_file)
    for char in char_dict:
        element = {"char":char, "num": char_dict[char]}
        dict_list.append(element)
    def sort_on(items):
        return items["num"]
    sorted_dict = dict_list.sort(key=sort_on, reverse=True)
    for item in dict_list:
        print(f"{item['char']}: {item['num']}")
def book_report(path_to_file):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print("---------- Word Count ----------")
    print(f"Found {get_num_words(path_to_file)} total words")
    print("--------- Character Count -------")
    char_report(path_to_file)
    print("============= END ===============")

    