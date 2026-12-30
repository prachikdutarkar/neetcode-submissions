from typing import List


def get_index_of_seven(nums: List[int]) -> int:
    first_occurence_of_seven = -1

    for idx, num in enumerate(nums):
        if num != 7:
            continue
        else:
            first_occurence_of_seven = idx
            break    
        
    return first_occurence_of_seven

def get_dist_between_sevens(nums: List[int]) -> int:
    occurence_of_sevens = []
    diff = 0

    for idx, num in enumerate(nums):
        if len(occurence_of_sevens) == 2:
            break

        if num == 7 and len(occurence_of_sevens) < 3:
            occurence_of_sevens.append(idx)     
                        
    return (occurence_of_sevens[1] - occurence_of_sevens[0])

# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
