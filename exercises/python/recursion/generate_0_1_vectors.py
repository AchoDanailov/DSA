# NOTE: after couple of hours I figured out the solution, but couldn't code it up.
def gen01(index: int, vector: list[int]) -> None:
    if index >= len(vector):
        print(*vector, sep='')
        return

    for n in range(0, 2):
        vector[index] = n
        gen01(index + 1, vector)

n: int = 3
vector: list[int] = [0] * n

first_index: int = 0
gen01(first_index, vector)