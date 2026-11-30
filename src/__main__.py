from .aliases import Coord
from .game_manager import GameManager
from .errors.GameErrors import GameError
from .consts import COORDS_TABLE
from time import sleep
from subprocess import run


def handle_coord_input() -> Coord:
    invalid = True
    x = -1
    y = -1
    while invalid:
        coord_str = input("please insert coord: ")
        if len(coord_str) != 2:
            continue
        for i, c in enumerate(coord_str):
            if i == 0 and c.isalpha() and c in COORDS_TABLE:
                x = COORDS_TABLE[c]
            elif i == 1 and c.isdigit() and c in COORDS_TABLE:
                y = COORDS_TABLE[c]
        if x != -1 and y != -1:
            return (x, y)


try:

    game = GameManager()
    print(game.board[(7, 1)].pos)
    sleep(3)

    while True:
        run("clear")
        print(game.board)
        coord = handle_coord_input()
        try:
            selected_piece = game.select_piece(coord)
            print(game.get_valid_moves(selected_piece))
            second_coord = handle_coord_input()
            game.play(selected_piece, second_coord)
        except GameError:
            print("Invalid")
            sleep(2)
except KeyboardInterrupt:
    print("\n\033[38;2;200;50;50mBye Bye\033[0m")
