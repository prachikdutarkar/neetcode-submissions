from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    char_count_dict = {}

    for elem in word:
        if elem not in char_count_dict:
            char_count_dict[elem] = 1  
        else:
            current_count = char_count_dict[elem]
            char_count_dict[elem] = current_count + 1
              
    return char_count_dict          

# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
