from .base import Piece
from .bishop import Bishop
from .knight import Knight
from .queen import Queen
from .rook import Rook
from src.aliases import Coord
from src.enums import Color, PieceType
from src.errors.InternalErrors import InvalidPiece
from src.consts import (
    WHITE_PAWN_DIRECTION, BLACK_PAWN_DIRECTION,
    WHITE_PAWN_TAKE_DIRECTIONS, BLACK_PAWN_TAKE_DIRECTIONS,
    BOARD_SIZE
    )


class Pawn(Piece):
    def __init__(self, color: Color, start_pos: Coord) -> None:
        super().__init__(color, start_pos, PieceType.PAWN)
        self.first_move = True
        self.en_passant = False
        self.en_passant_move = None

    def __repr__(self) -> str:
        if self.color == Color.WHITE:
            return "♟"
        return "♙"

    @Piece.pos.setter
    def pos(self, new: Coord) -> None:
        if new != self.pos:
            self.first_move = False
        Piece.pos.__set__(self, new)

    def promote(self, piece_type: PieceType) -> Rook | Queen | Bishop | Knight:
        match piece_type:
            case PieceType.BISHOP:
                return Bishop(self.color, self.pos)
            case PieceType.ROOK:
                return Rook(self.color, self.pos)
            case PieceType.QUEEN:
                return Queen(self.color, self.pos)
            case PieceType.KNIGHT:
                return Knight(self.color, self.pos)
            case _:
                raise InvalidPiece()

    def possible_moves(self, board: list[list[Piece | None]]) -> list[Coord]:
        moves = []
        directions = WHITE_PAWN_DIRECTION
        take_directions = WHITE_PAWN_TAKE_DIRECTIONS
        if self.color == Color.BLACK:
            directions = BLACK_PAWN_DIRECTION
            take_directions = BLACK_PAWN_TAKE_DIRECTIONS
        cx, cy = self.pos
        for x, y in take_directions:
            nx, ny = cx + x, cy + y
            if not (0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE):
                continue
            dest_content = board[ny][nx]
            if self.can_move((nx, ny), board) and dest_content:
                moves.append((nx, ny))
            dest_content = board[cy][nx]
            if isinstance(dest_content, Pawn) and dest_content.en_passant:
                moves.append((nx, ny))
                self.en_passant_move = (nx, cy)
        dx, dy = directions[0]
        nx, ny = cx + dx, cy + dy
        if self.can_move((nx, ny), board):
            moves.append((nx, ny))
        if self.first_move and (nx, ny) in moves:
            nx, ny = nx + dx, ny + dy
            if self.can_move((nx, ny), board):
                moves.append((nx, ny))
        return moves

    def en_passant_check(self, dest: Coord,
                         board: list[list[Piece | None]]) -> bool:
        if not self.first_move:
            self.en_passant = False
        dx, dy = dest
        cx, cy = self.pos
        if abs(dy - cy) != 2:
            self.en_passant = False
        elif 0 <= dx - 1 < BOARD_SIZE:
            neighbor = board[dy][dx - 1]
            if isinstance(neighbor, Pawn) and neighbor.color != self.color:
                self.en_passant = True
        elif 0 <= dx + 1 < BOARD_SIZE:
            neighbor = board[dy][dx + 1]
            if isinstance(neighbor, Pawn) and neighbor.color != self.color:
                self.en_passant = True
        return self.en_passant

    def can_eat(self, piece: Piece | None,
                pos: Coord | None = None) -> bool:
        if piece is None:
            return True
        elif piece.color == self.color:
            return False
        take_direction = -1
        if self.color == Color.BLACK:
            take_direction = 1
        px, py = piece.pos
        if pos:
            px, py = pos
        cx, cy = self.pos
        diff_x = px - cx
        diff_y = py - cy
        return abs(diff_x) == 1 and diff_y == take_direction
