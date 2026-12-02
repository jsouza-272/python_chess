from .enums import Color, PieceType
from .pieces import Piece, Pawn
from .aliases import Coord, Moves
from .board import Board
from .errors.GameErrors import (
    InvalidPieceError, InvalidMovementError
)


class GameManager:
    def __init__(self) -> None:
        self.board = Board()
        self.white_turn = True
        self.black_turn = False
        self.valid_moves: Moves = []
        self.dead_pieces: dict[Color, list[Piece]] = {
            Color.WHITE: [],
            Color.BLACK: []
            }
        self.__last_selected_piece: Piece | None = None
        self.can_promote = False
        self.debug = False

    def reset_game(self) -> None:
        self.board.reset_board()

    def select_piece(self, piece_pos: Coord) -> Piece:
        piece = self.board[piece_pos]
        if not piece:
            raise InvalidPieceError()
        if piece.color == Color.WHITE and self.white_turn:
            return piece
        elif piece.color == Color.BLACK and self.black_turn:
            return piece
        raise InvalidPieceError()

    def get_valid_moves(self, piece: Piece) -> Moves:
        if piece not in self.board:
            raise InvalidPieceError()
        self.valid_moves = self.board.possible_moves(piece.pos)
        return self.valid_moves

    def play(self, piece: Piece, dest: Coord) -> None:
        if dest not in self.valid_moves and not self.debug:
            raise InvalidMovementError()
        elif not self.white_turn and piece.color == Color.WHITE:
            raise InvalidMovementError()
        elif not self.black_turn and piece.color == Color.BLACK:
            raise InvalidMovementError()
        moved_piece, dest_content, en_passant = self.board.move(
            piece.pos,
            dest
        )
        if not moved_piece:
            raise InvalidMovementError()
        if dest_content:
            self.dead_pieces[dest_content.color].append(dest_content)
        if en_passant:
            self.dead_pieces[en_passant.color].append(en_passant)
        self.__last_selected_piece = moved_piece
        self.can_promote = self.board.can_promote(moved_piece)
        self.white_turn = not self.white_turn
        self.black_turn = not self.black_turn

    def promote(self, piece_type: PieceType) -> bool:
        assert isinstance(self.__last_selected_piece, Pawn)
        try:
            promoted_pawn = self.__last_selected_piece.promote(piece_type)
            self.board[self.__last_selected_piece.pos] = promoted_pawn
            self.__last_selected_piece = None
        except ValueError:
            return False
        return True
