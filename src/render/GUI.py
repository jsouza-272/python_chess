import sys
import time
import pygame
from src.aliases import Moves
from src.enums import Color, PieceType
from .load_images import load_image
from src.pieces import Piece
from src.errors.LoadFileError import LoadFileError
from src.errors.InternalErrors import InternalError
from src.consts import (
    DIAMOND_PATH, TILE_SIZE, DEFAULT_DISPLAY_SIZE, DESKTOP_SIZE_4K,
    OFFSET, BLACK_PATH, WHITE_PATH, TABLE_PATH, KING_DIR,
    PAWN_DIR, ROOK_DIR, QUEEN_DIR, BISHOP_DIR, KNIGHT_DIR,
    ASSETS_DIR
)


class GUI:
    def __init__(self):
        pygame.init()
        self.scale = 1
        try:
            if DESKTOP_SIZE_4K == pygame.display.get_desktop_sizes()[0]:
                self.scale = 2
        except IndexError:
            raise InternalError()
        self.pieces_images = self.__load_pieces_images()
        self.table_image = self.__load_table_image()
        self.diamond_image = self.__load_diamond_image()
        self.win_x, self.win_y = DEFAULT_DISPLAY_SIZE
        self.win_x *= self.scale
        self.win_y *= self.scale
        print(self.win_x, self.win_y)
        self.screen = pygame.display.set_mode(
            (self.win_x, self.win_y),
            pygame.NOFRAME
            )

    def __load_diamond_image(self) -> pygame.Surface:
        try:
            return load_image(ASSETS_DIR / DIAMOND_PATH, self.scale)
        except LoadFileError as error:
            self.__error(error)

    def __load_table_image(self) -> pygame.Surface:
        try:
            return load_image(ASSETS_DIR / TABLE_PATH, self.scale)
        except LoadFileError as error:
            self.__error(error)

    def __load_pieces_images(self) -> dict[PieceType,
                                           dict[Color, pygame.Surface]]:
        try:
            return {
                PieceType.PAWN: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / PAWN_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / PAWN_DIR / BLACK_PATH,
                        self.scale)
                },
                PieceType.QUEEN: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / QUEEN_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / QUEEN_DIR / BLACK_PATH,
                        self.scale)
                },
                PieceType.KING: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / KING_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / KING_DIR / BLACK_PATH,
                        self.scale)
                },
                PieceType.KNIGHT: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / KNIGHT_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / KNIGHT_DIR / BLACK_PATH,
                        self.scale)
                },
                PieceType.ROOK: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / ROOK_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / ROOK_DIR / BLACK_PATH,
                        self.scale)
                },
                PieceType.BISHOP: {
                    Color.WHITE: load_image(
                        ASSETS_DIR / BISHOP_DIR / WHITE_PATH,
                        self.scale),
                    Color.BLACK: load_image(
                        ASSETS_DIR / BISHOP_DIR / BLACK_PATH,
                        self.scale)
                }
            }
        except LoadFileError as error:
            self.__error(error)

    def __error(self, error: LoadFileError) -> None:
        screen = pygame.display.set_mode((300, 100))
        font = pygame.font.SysFont(None, 20)
        text1 = font.render(f"Load assets error {error.error},",
                            1,
                            (0, 0, 0))
        text2 = font.render(f" in file {error.file_path}",
                            1,
                            (0, 0, 0))
        center1 = text1.get_rect(center=(150, 50 - text1.get_size()[1]))
        center2 = text1.get_rect(center=(150, 50 + text2.get_size()[1]))
        start = time.perf_counter()
        while time.perf_counter() - start <= 10:
            screen.fill((255, 255, 255))
            screen.blit(text1, center1)
            screen.blit(text2, center2)
            pygame.display.flip()
        pygame.quit()
        sys.exit(1)

    def render(self, board: list[list[Piece | None]],
               valid_moves: Moves):
        self.screen.fill((33, 102, 121))
        self.screen.blit(self.table_image, (OFFSET * self.scale,
                                            OFFSET * self.scale))
        for y, line in enumerate(board):
            for x, content in enumerate(line):
                if content:
                    self.screen.blit(
                        self.pieces_images[content.type][content.color],
                        ((x * TILE_SIZE + OFFSET) * self.scale,
                         (y * TILE_SIZE + OFFSET) * self.scale)
                    )
                if (x, y) in valid_moves:
                    self.screen.blit(
                        self.diamond_image,
                        ((x * TILE_SIZE + OFFSET) * self.scale,
                         (y * TILE_SIZE + OFFSET) * self.scale)
                    )
        pygame.display.flip()
