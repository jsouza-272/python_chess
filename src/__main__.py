from .aliases import Coord
from .game_manager import GameManager
from .errors.GameErrors import GameError
from .errors.InternalErrors import InternalError
from .consts import COORDS_TABLE
from .enums import PieceType
from .render import GUI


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


def promote(game: GameManager):
    types_list = [PieceType.QUEEN, PieceType.ROOK,
                  PieceType.BISHOP, PieceType.KNIGHT,
                  PieceType.PAWN, PieceType.KING]
    while True:
        try:
            for i, _ in enumerate(types_list, start=1):
                print(i, _)
            selected = int(input("select a piece: "))
            if selected > 6 or selected < 1:
                raise ValueError()
            game.promote(types_list[selected-1])
            return
        except ValueError:
            print("pls select a number 1-6: ")
        except InternalError:
            print("internal")


try:

    game = GameManager()
    gui = GUI()
    valid_moves = []
    while True:
        try:
            gui.render(game.board.board, game.valid_moves)
            game.handle_input(gui.scale)
            if game.last_pos:
                selected_piece = game.select_piece(game.last_pos)
                valid_moves = game.get_valid_moves(selected_piece)
            if game.last_pos and game.last_dest:
                game.play(selected_piece, game.last_dest)
                if game.can_promote:
                    promote(game)
        except GameError:
            pass
except KeyboardInterrupt:
    print("\n\033[38;2;200;50;50mBye Bye\033[0m")
