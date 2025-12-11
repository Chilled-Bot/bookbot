def count_words(file_content):
    return len(file_content.split()) 

def count_chars(file_content):
    num_per_chars = {}
    for char in file_content:
        if char.isalpha():
            lower_char = char.lower()
            if lower_char not in num_per_chars:
                num_per_chars[lower_char] = 1
            else:
                num_per_chars[lower_char] += 1
    return num_per_chars

def sort_chars_count(chars_dict):
    new_list= []
    for char in chars_dict:
        new_list.append({"char":char, "num":chars_dict[char]})
    def sort_on(items):
        return items["num"]
    new_list.sort(reverse=True, key=sort_on)
    
    return new_list