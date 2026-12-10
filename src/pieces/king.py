from .base import Piece
from src.enums import Color, PieceType
from src.aliases import Coord, Moves
from src.consts import (
    KING_DIRECTION, QUEEN_DIRECTION, KNIGHT_DIRECTION,
    BOARD_SIZE
    )


class King(Piece):
    def __init__(self, color: Color, start_pos: Coord) -> None:
        super().__init__(color, start_pos, PieceType.KING)
        self.in_check = False
        self.first_move = True

    def __repr__(self) -> str:
        if self.color == Color.WHITE:
            return "♚"
        return "♔"

    @Piece.pos.setter
    def pos(self, new: Coord) -> None:
        if new != self.pos:
            self.first_move = False
        Piece.pos.__set__(self, new)

    def verify_check(self, board: list[list[Piece | None]],
                     dest: Coord | None = None,
                     simulate: bool = False) -> bool:
        dx, dy = self.pos
        if dest is not None:
            dx, dy = dest
        for x, y in KNIGHT_DIRECTION:
            nx, ny = dx + x, dy + y
            if not (0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE):
                continue
            square_content = board[ny][nx]
            if square_content is None:
                continue
            elif square_content.can_eat(self, (dx, dy)):
                if not simulate:
                    self.in_check = True
                return False
        for x, y in QUEEN_DIRECTION:
            nx, ny = dx + x, dy + y
            while (0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE):
                square_content = board[ny][nx]
                if square_content is None:
                    nx, ny = nx + x, ny + y
                elif square_content.can_eat(self, (dx, dy)):
                    if not simulate:
                        self.in_check = True
                    return False
                else:
                    break
        if not simulate:
            self.in_check = False
        return True

    def can_move(self, dest: Coord, board: list[list[Piece | None]]) -> bool:
        dx, dy = dest
        if not (0 <= dx < BOARD_SIZE and 0 <= dy < BOARD_SIZE):
            return False
        dest_content = board[dy][dx]
        if dest_content and dest_content.color == self.color:
            return False
        return (self.verify_check(board, (dx, dy), simulate=True)
                and self.can_eat(dest_content))

    def possible_moves(self, board: list[list[Piece | None]]) -> list[Coord]:
        moves = []
        cx, cy = self.pos
        for x, y in KING_DIRECTION:
            nx, ny = cx + x, cy + y
            if self.can_move((nx, ny), board):
                moves.append((nx, ny))
        return moves

    def can_eat(self, piece: Piece | None,
                pos: Coord | None = None) -> bool:
        if piece is None:
            return True
        if piece.color == self.color:
            return False
        px, py = piece.pos
        if pos:
            px, py = pos
        cx, cy = self.pos
        diff_x = px - cx
        diff_y = py - cy
        if max(abs(diff_x), abs(diff_y)) == 1:
            return True
        elif self.first_move and abs(diff_x) == 2 and abs(diff_y) == 0:
            return True
        return False

    def roque_moves(self, board: list[list[Piece | None]]) -> Moves:
        if not self.first_move:
            return []
        moves = []
        x, y = self.pos
        if (self.can_move((x + 1, y), board)
                and self.can_move((x + 2, y), board)):
            moves.append((x + 2, y))
        if (self.can_move((x - 1, y), board)
                and self.can_move((x - 2, y), board)):
            moves.append((x - 2, y))
        return moves
