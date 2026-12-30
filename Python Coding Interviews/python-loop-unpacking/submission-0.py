from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    curr_max_score = 0
    stud_name = ""
 
    for name, score in scores:
        if curr_max_score > score:
            continue
        else:
            curr_max_score = score
            stud_name = name
 
    return stud_name

# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
