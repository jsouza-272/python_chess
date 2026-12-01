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

    def move(self, piece_coord: Coord, dest: Coord) -> tuple[Piece | None,
                                                             Piece | None,
                                                             Piece | None]:
        px, py = piece_coord
        dx, dy = dest
        piece = self.board[py][px]
        dest_content = self.board[dy][dx]
        en_passant_content = None
        print(piece)
        if piece:
            self.board[py][px] = None
            self.board[dy][dx] = piece
            if isinstance(piece, Pawn):
                piece.en_passant_check(dest, self.board)
                print(piece.en_passant)
                print(piece.en_passant_move)
                if (piece.en_passant_move
                        and dx - piece.en_passant_move[0] == 0):
                    epx, epy = piece.en_passant_move
                    en_passant_content = self.board[epy][epx]
                    self.board[epy][epx] = None
                    piece.en_passant_move = None
            piece.pos = dest
            if piece.color == Color.WHITE:
                self.black_king.verify_check(self.board)
                print("check >>", self.black_king, self.black_king.in_check)
            else:
                self.white_king.verify_check(self.board)
                print("check >>", self.white_king, self.white_king.in_check)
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
                    self.board, simulate=True)
            else:
                can_move = self.black_king.verify_check(
                    self.board, simulate=True)
            self.board[py][px] = piece
            self.board[dy][dx] = dest_content
        return can_move

    def possible_moves(self, coord: Coord) -> list[Coord]:
        x, y = coord
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            return []
        content = self.board[y][x]
        if content is None:
            return []
        possible_moves = content.possible_moves(self.board)
        print(possible_moves)
        moves = []
        for movement in possible_moves:
            if self.__can_move(coord, movement):
                moves.append(movement)
        return moves

    def can_promote(self, piece: Piece) -> bool:
        if not isinstance(piece, Pawn):
            return False
        elif piece.color == Color.WHITE:
            return piece.pos[1] == 0
        return piece.pos[1] == BOARD_SIZE - 1
