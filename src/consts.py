from pathlib import Path
from .enums import PieceType


COORDS_TABLE = {
    "a": 0,
    "b": 1,
    "c": 2,
    "d": 3,
    "e": 4,
    "f": 5,
    "g": 6,
    "h": 7,
    "1": 0,
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4,
    "6": 5,
    "7": 6,
    "8": 7
    }

BOARD_SIZE = 8

WHITE_PAWN_DIRECTION = [(0, -1)]
BLACK_PAWN_DIRECTION = [(0, 1)]
ROOK_DIRECTION = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP_DIRECTION = [(-1, -1), (1, 1), (-1, 1), (1, -1)]
KNIGHT_DIRECTION = [(-1, -2), (1, -2), (-2, 1), (-2, -1),
                    (2, 1), (2, -1), (1, 2), (-1, 2)]
QUEEN_DIRECTION = BISHOP_DIRECTION + ROOK_DIRECTION
KING_DIRECTION = BISHOP_DIRECTION + ROOK_DIRECTION
KING_CHECK_DIRECTION = ROOK_DIRECTION + BISHOP_DIRECTION + KNIGHT_DIRECTION

WHITE_PAWN_TAKE_DIRECTIONS = [(1, -1), (-1, -1)]
BLACK_PAWN_TAKE_DIRECTIONS = [(1, 1), (-1, 1)]

WHITE_START_POS = {
    PieceType.PAWN: [(c, 6) for c in range(BOARD_SIZE)],
    PieceType.ROOK: [(0, 7), (7, 7)],
    PieceType.BISHOP: [(2, 7), (5, 7)],
    PieceType.KNIGHT: [(1, 7), (6, 7)],
    PieceType.QUEEN: [(3, 7)],
    PieceType.KING: [(4, 7)]
}
BLACK_START_POS = {
    k: [(x, BOARD_SIZE - 1 - y) for x, y in v]
    for k, v in WHITE_START_POS.items()
}

# sizes in pixels
TILE_SIZE = 50
OFFSET = 100
DESKTOP_SIZE_4K = (3840, 2.160)
DEFAULT_DISPLAY_SIZE = (TILE_SIZE * BOARD_SIZE + OFFSET * 2,
                        TILE_SIZE * BOARD_SIZE + OFFSET * 2)

# Paths
ASSETS_DIR = Path("assets")
BISHOP_DIR = Path("bishop")
KING_DIR = Path("king")
KNIGHT_DIR = Path("knight")
PAWN_DIR = Path("pawn")
QUEEN_DIR = Path("queen")
ROOK_DIR = Path("rook")
TABLE_PATH = Path("table.svg")
DIAMOND_PATH = Path("diamond.svg")
WHITE_PATH = Path("WHITE.svg")
BLACK_PATH = Path("BLACK.svg")
WARNING_TILE_PATH = Path("warning_tile.svg")
PIECES_DIRS = {
    "bishop", "king", "knight", "pawn",
    "queen", "rook"
}
