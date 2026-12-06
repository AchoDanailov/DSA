from collections.abc import Callable

def read_labirinth(height: int, width: int) -> list[list[str]]:
    labirinth: list[list[str]] = []
    while height > 0:
        read_line: str = input()
        if len(read_line) != width:
            raise ValueError(f"Line length must be {width}.")

        curr_line: list[str] = list(read_line)
        labirinth.append(curr_line)
        height -= 1
        
    return labirinth

def char_at(position: tuple[int, int], labirinth: list[list[str]]) -> str:
    return labirinth[position[0]][position[1]]

def index_out_of_range(position: tuple[int, int], labirinth: list[list[str]]) -> bool:
    if position[0] < 0 or position[0] >= len(labirinth) or position[1] < 0 or position[1] >= len(labirinth[0]):
        return True
    return False

def next_position(curr_position: tuple[int, int], direction: str) -> tuple[int, int]:
    if direction == "U":
        return (curr_position[0] - 1, curr_position[1])
    elif direction == "R":
        return (curr_position[0], curr_position[1] + 1)
    elif direction == "D":
        return (curr_position[0] + 1, curr_position[1])
    elif direction == "L":
        return (curr_position[0], curr_position[1] - 1)
    else:
        raise ValueError("Invalid direction. Valid directions: U, R, D, L")

directions: dict[str, str] = {
     "up": "U" ,
     "right": "R",
     "down": "D",
     "left": "L"
}

direction_to_next_position_map: dict[str, Callable[[tuple[int, int]], tuple[int, int]]] = {
    "up": lambda curr_position: next_position(curr_position, directions["up"]),
    "right": lambda curr_position: next_position(curr_position, directions["right"]),
    "down": lambda curr_position: next_position(curr_position, directions["down"]),
    "left": lambda curr_position: next_position(curr_position, directions["left"]),
}

def find_all_paths(
        position: tuple[int, int], 
        labirinth: list[list[str]], 
        path: list[str],
        direction: str
    ) -> bool:
    if index_out_of_range(position, labirinth):
        return False 

    curr_char: str = char_at(position, labirinth)
    if curr_char == '*' or curr_char == 'x':
        return False

    if curr_char == 'e':
        path.append(directions[direction])
        print(*path, sep='')
        return True

    labirinth[position[0]][position[1]] = 'x'

    if position != (0, 0):
        path.append(directions[direction])

    for direction in directions:
        is_perspective_path: bool = find_all_paths(
            position=direction_to_next_position_map[direction](position),
            labirinth=labirinth, 
            path=path,
            direction=direction
        )

        if is_perspective_path:
            path.pop()

    labirinth[position[0]][position[1]] = '-'
    return True

# ---


height: int = int(input())
width: int = int(input())
labirinth: list[list[str]] = read_labirinth(height, width)

start_position: tuple[int, int] = (0, 0)
path: list[str] = list[str]()

find_all_paths(start_position, labirinth, path, '')