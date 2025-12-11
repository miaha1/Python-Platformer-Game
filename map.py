"""map module"""
import sys
from sys import exit
import pygame
import pygame.mixer
from settings import Settings


class Map:
    """class to manage game map"""

    def __init__(self, ai_game, data):
        super().__init__()
        self.tile_list = []

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        # Load image
        self.dirt_img = pygame.image.load("assets/dirt.png")
        self.grass_img = pygame.image.load("assets/grass.png")
        self.block_img = pygame.image.load("assets/block.png")

        # self.tile_group = pygame.sprite.Group()
        self.load_tiles(data)
        self.player_touched_block = False

    def load_tiles(self, data):
        """terating through the data and calling add_tile for each tile."""
        for row_count, row in enumerate(data):
            for col_count, tile_value in enumerate(row):
                # Call the method to add each tile to the tile_list
                self.add_tile(tile_value, col_count, row_count)

    def add_tile(self, tile_value, col_count, row_count):
        """Add a tile to the tile_list based on the provided tile_value."""
        if tile_value in [1, 2, 3]:
            tile_img = None
            if tile_value == 1:
                tile_img = pygame.transform.scale(self.dirt_img, (36, 36))
            elif tile_value == 2:
                tile_img = pygame.transform.scale(self.grass_img, (36, 36))
            elif tile_value == 3:
                tile_img = pygame.transform.scale(self.block_img, (36, 36))

            # If a valid tile image is determined, create a tile tuple and add it to tile_list
            if tile_img:
                image_rect = tile_img.get_rect()
                image_rect.x = col_count * 36
                image_rect.y = row_count * 36
                tile = (tile_img, image_rect)
                self.tile_list.append(tile)

    def draw(self):
        for tile in self.tile_list:
            self.screen.blit(tile[0], tile[1])
            # pygame.draw.rect(self.screen, (255, 255, 255), tile[1], 2)
