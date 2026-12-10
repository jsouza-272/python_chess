from functools import lru_cache

from .aliases import Coord
from .errors.InternalErrors import InvalidPiece, InvalidPosError
from .enums import Color, PieceType
from .pieces import (
    Piece, King, Queen, Bishop,
    Rook, Pawn, Knight
    )
from .consts import (
    WHITE_START_POS, BLACK_START_POS, BOARD_SIZE
)


class Board:
    def __init__(self) -> None:
        self.white_king = King(
            Color.WHITE,
            WHITE_START_POS[PieceType.KING][-1]
            )
        self.black_king = King(
            Color.BLACK,
            BLACK_START_POS[PieceType.KING][-1]
            )
        self.board = self.__build_board()
        self.roque_moves = []
        self.en_passant_piece: Pawn | None = None

    def __str__(self) -> str:
        board_rep = "  A B C D E F G H\n"
        for i, line in enumerate(self.board, start=1):
            board_rep += f"{i} "
            for _ in line:
                if _ is None:
                    board_rep += "□ "
                else:
                    board_rep += f"{_!r} "
            board_rep += "\n"
        return board_rep

    def __build_board(self) -> list[list[Piece | None]]:
        board: list[list[Piece | None]] = [
            [None for x in range(BOARD_SIZE)]
            for y in range(BOARD_SIZE)
            ]
        for k in WHITE_START_POS.keys():
            for x, y in WHITE_START_POS[k]:
                if k == PieceType.PAWN:
                    board[y][x] = Pawn(Color.WHITE, (x, y))
                elif k == PieceType.KING:
                    board[y][x] = self.white_king
                elif k == PieceType.QUEEN:
                    board[y][x] = Queen(Color.WHITE, (x, y))
                elif k == PieceType.ROOK:
                    board[y][x] = Rook(Color.WHITE, (x, y))
                elif k == PieceType.KNIGHT:
                    board[y][x] = Knight(Color.WHITE, (x, y))
                elif k == PieceType.BISHOP:
                    board[y][x] = Bishop(Color.WHITE, (x, y))
                else:
                    raise InvalidPiece(f"{k} not is a valid piece")
        for k in BLACK_START_POS.keys():
            for x, y in BLACK_START_POS[k]:
                if k == PieceType.PAWN:
                    board[y][x] = Pawn(Color.BLACK, (x, y))
                elif k == PieceType.KING:
                    board[y][x] = self.black_king
                elif k == PieceType.QUEEN:
                    board[y][x] = Queen(Color.BLACK, (x, y))
                elif k == PieceType.ROOK:
                    board[y][x] = Rook(Color.BLACK, (x, y))
                elif k == PieceType.KNIGHT:
                    board[y][x] = Knight(Color.BLACK, (x, y))
                elif k == PieceType.BISHOP:
                    board[y][x] = Bishop(Color.BLACK, (x, y))
                else:
                    raise InvalidPiece(f"{k} not is a valid piece")
        return board

    def __getitem__(self, key: Coord) -> Piece | None:
        x, y = key
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            return None
        return self.board[y][x]

    def __setitem__(self, key: Coord, value: Piece | None):
        x, y = key
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            raise InvalidPosError()
        self.board[y][x] = value

    def __contains__(self, item) -> bool:
        for line in self.board:
            if item in line:
                return True
        return False

    def reset_board(self) -> None:
        self.white_king = King(
            Color.WHITE,
            WHITE_START_POS[PieceType.KING][-1]
            )
        self.black_king = King(
            Color.BLACK,
            BLACK_START_POS[PieceType.KING][-1]
            )
        self.board = self.__build_board()
        self.roque_moves = []
        self.en_passant_piece = None

    def move(self, piece_coord: Coord, dest: Coord) -> tuple[Piece | None,
                                                             Piece | None,
                                                             Piece | None]:
        px, py = piece_coord
        dx, dy = dest
        piece = self.board[py][px]
        dest_content = self.board[dy][dx]
        en_passant_content = None
        if piece:
            self.board[py][px] = None
            self.board[dy][dx] = piece
            if isinstance(piece, Pawn):
                if piece.en_passant_check(dest, self.board):
                    self.en_passant_piece = piece
                is_same = self.en_passant_piece is piece
                if not is_same and self.en_passant_piece:
                    if piece.en_passant_move:
                        epx, epy = piece.en_passant_move
                        if dx - epx == 0:
                            self.board[epy][epx] = None
                piece.en_passant_move = None
            elif isinstance(piece, King):
                if dest in self.roque_moves:
                    if dx - px > 0:
                        rook = self.board[py][-1]
                        if not (rook and isinstance(rook, Rook)
                                and rook.first_move):
                            raise InvalidPiece()
                        rx, ry = rook.pos
                        self.board[ry][rx] = None
                        self.board[ry][dx - 1] = rook
                        rook.pos = (dx - 1, ry)
                    elif dx - px < 0:
                        rook = self.board[py][0]
                        if not (rook and isinstance(rook, Rook)
                                and rook.first_move):
                            raise InvalidPiece()
                        rx, ry = rook.pos
                        self.board[ry][rx] = None
                        self.board[ry][dx + 1] = rook
                        rook.pos = (dx + 1, ry)
            if (self.en_passant_piece
                    and self.en_passant_piece is not piece):
                x, y = self.en_passant_piece.pos
                if 0 <= x - 1 < BOARD_SIZE:
                    content = self.board[y][x - 1]
                    if content and isinstance(content, Pawn):
                        if content.en_passant_move:
                            content.en_passant_move = None
                if 0 <= x + 1 < BOARD_SIZE:
                    content = self.board[y][x + 1]
                    if content and isinstance(content, Pawn):
                        if content.en_passant_move:
                            content.en_passant_move = None
                self.en_passant_piece.en_passant = False
                self.en_passant_piece = None
            self.roque_moves = []
            piece.pos = dest
            if piece.color == Color.WHITE:
                self.black_king.verify_check(self.board)
            else:
                self.white_king.verify_check(self.board)
        return (piece, dest_content, en_passant_content)

    def __can_move(self, piece_coord: Coord, dest: Coord) -> bool:
        px, py = piece_coord
        dx, dy = dest
        piece = self.board[py][px]
        dest_content = self.board[dy][dx]
        can_move = False
        if piece:
            self.board[py][px] = None
            self.board[dy][dx] = piece
            if piece.color == Color.WHITE:
                can_move = self.white_king.verify_check(
                    self.board,
                    dest=dest if isinstance(piece, King) else None,
                    simulate=True)
            else:
                can_move = self.black_king.verify_check(
                    self.board,
                    dest=dest if isinstance(piece, King) else None,
                    simulate=True)
            self.board[py][px] = piece
            self.board[dy][dx] = dest_content
        return can_move

    @lru_cache(maxsize=1)
    def possible_moves(self, coord: Coord) -> list[Coord]:
        x, y = coord
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            return []
        content = self.board[y][x]
        if content is None:
            return []
        moves = []
        roque_moves = []
        possible_moves = content.possible_moves(self.board)
        if isinstance(content, King):
            roque_moves = content.roque_moves(self.board)
            for rx, ry in roque_moves:
                rook = None
                if rx - x > 0:
                    rook = self.board[y][-1]
                    if (rook and isinstance(rook, Rook) and rook.first_move
                            and rook.can_move((rx - 1, ry), self.board)):
                        possible_moves.append((rx, ry))
                elif rx - x < 0:
                    rook = self.board[y][0]
                    if (rook and isinstance(rook, Rook) and rook.first_move
                            and rook.can_move((rx + 1, ry), self.board)):
                        possible_moves.append((rx, ry))
        for movement in possible_moves:
            if self.__can_move(coord, movement):
                moves.append(movement)
                if movement in roque_moves:
                    self.roque_moves.append(movement)
        return moves

    def can_promote(self, piece: Piece) -> bool:
        if not isinstance(piece, Pawn):
            return False
        elif piece.color == Color.WHITE:
            return piece.pos[1] == 0
        return piece.pos[1] == BOARD_SIZE - 1
