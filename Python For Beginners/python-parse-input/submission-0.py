from typing import List

def read_integers() -> List[int]:
    user_input = input().split(",")

    res = []
    for elem in user_input:
        res.append(int(elem))

    return res

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
