"""Main module to run the game"""
import time
from sys import exit
import pygame
import pygame.mixer
from player import Player
from enemy import Enemy
from enemy2 import Enemy2
from blankey import Blankey
from settings import Settings
from map import Map


class Game:
    """OVerall class to manage game assets and behavior."""

    def __init__(self):
        # Initialize the game and create game resources
        pygame.init()
        pygame.mixer.init()

        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        # load images
        self.ground_surface = pygame.image.load("character/Background.png")
        pygame.display.set_caption("Platformer")
        # Resize the image to a smaller size
        new_width = 288 * 3  # Adjust this value to the desired width
        new_height = 208 * 3  # Adjust this value to the desired height
        self.ground_surface = pygame.transform.scale(
            self.ground_surface, (new_width, new_height)
        )
        # load sound fx
        self.failing_sound = pygame.mixer.Sound("sounds/failing.wav")
        self.winning_sound = pygame.mixer.Sound("sounds/winning.wav")

        # create the characters objects
        self.player = Player(self, 90, 450)
        self.enemy = Enemy(self)
        self.enemy2 = Enemy2(self)
        self.blankey = Blankey(self)
        self.map = Map(self, self.settings.map_data)

        self.font = pygame.font.Font(None, 36)
        # scrooling background data

    def run_game(self):
        """Start the main loop for the game"""
        while True:
            self._check_events()
            self._update_screen()
            self._check_enemy_collision()
            if self.player.rect.x >= 730 and self.player.rect.y == 48:
                pygame.mixer.Sound.play(self.winning_sound)
                print("WINNER!")
                pygame.mixer.music.stop()  # Stop background music
                pygame.display.flip()  # Ensure the screen is updated
                time.sleep(2)
                pygame.quit()
                exit()

    def _check_events(self):
        # key = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.player.moving_right = True
            self.player.orientation = 1
        elif event.key == pygame.K_LEFT:
            self.player.moving_left = True
            self.player.orientation = -1
        elif event.key == pygame.K_SPACE and not self.player.jumped:
            self.player.jumping = True
            self.player.jumped = True

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.player.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.player.moving_left = False
        elif event.key == pygame.K_SPACE:
            self.player.jumped = False

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.blit(self.ground_surface, (0, 0))
        self.map.draw()
        self.player.blitme()
        self.player.update()
        self.enemy.blitme()
        self.enemy.update()
        self.enemy2.blitme()
        self.enemy2.update()
        self.blankey.blitme()
        self.blankey.update()
        pygame.display.update()
        self.clock.tick(60)

    def _check_enemy_collision(self):
        """Check for collision between players."""
        collidable_sprites = [self.enemy, self.blankey, self.enemy2]

        for sprite in collidable_sprites:
            if pygame.sprite.collide_rect(self.player, sprite):
                # Collision detected with either enemy or blankey
                self.player.animate(self.player.hurting_frames, 70)
                pygame.mixer.Sound.play(self.failing_sound)
                break  # Exit the loop after detecting the first collision


if __name__ == "__main__":
    # Make a game instance, and run the game.
    ai = Game()
    ai.run_game()
