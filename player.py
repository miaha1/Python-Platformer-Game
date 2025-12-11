"""player module"""
import pygame
import pygame.mixer
from pygame import Rect
from pygame.sprite import Sprite
from pygame.locals import *
from map import Map
from settings import Settings


class Player(Sprite):
    """player class"""

    def __init__(self, ai_game, x, y):
        super().__init__()

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = Settings()
        # Idle sprites
        self.idle_frames = self.load_sprites("character/idle", 3)
        self.idle_frames = [
            pygame.transform.scale(frame, (60, 60)) for frame in self.idle_frames
        ]

        # Running sprites
        self.running_frames = self.load_sprites("character/run", 6)
        self.running_frames = [
            pygame.transform.scale(frame, (60, 60)) for frame in self.running_frames
        ]

        # Jump sprites
        # self.jumping_frames = pygame.image.load("character/jump002.png")
        self.jumping_frames = self.load_sprites("character/jump", 7)
        self.jumping_frames = [
            pygame.transform.scale(frame, (60, 60)) for frame in self.jumping_frames
        ]
        self.jumping_sound = pygame.mixer.Sound("sounds/jump.wav")

        # hurt sprite
        self.hurting_frames = self.load_sprites("character/death", 7)
        self.hurting_frames = [
            pygame.transform.scale(frame, (60, 60)) for frame in self.hurting_frames
        ]

        # Death sprites
        self.death_frames = self.load_sprites("character/death", 7)

        self.current_frame = 0  # keep track of current frame
        self.image = self.idle_frames[self.current_frame]

        # Set the initial frame and rect
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y
        self.vel_y = 0
        self.jumped = False

        self.width = self.image.get_width()
        self.height = self.image.get_height()

        # Collision box
        self.collision_box = None

        # running speed
        self.player_speed = 2

        # Movement flags; start with a ship that's not moving.
        self.moving_right = False
        self.moving_left = False
        self.moving_down = False
        self.jumping = False
        self.jumped = False

        # Orientation variable (1 for right, -1 for left)
        self.orientation = 1
        self.map = Map(self, self.settings.map_data)
        # Animation timer
        self.animation_timer = pygame.time.get_ticks()

    def load_sprites(self, path, num_sprites):
        """load the images"""
        sprites = []
        for i in range(num_sprites):
            path_name = f"{path}00{i}.png"
            image = pygame.image.load(path_name)
            sprites.append(image)
        return sprites

    def update(self):
        dx = 0
        dy = 0
        # if self.jumping:
        if self.jumping and self.jumped is False:
            pygame.mixer.Sound.play(self.jumping_sound)  # jumping sound
            self.vel_y = -15
            self.jumped = True
        if self.moving_left:
            dx -= 5
            self.orientation = -1  # Set orientation to right
            self.animate(self.running_frames, 100)

        if self.moving_right:
            dx += 5
            self.orientation = 1  # Set orientation to right
            self.animate(self.running_frames, 100)
        else:
            # If not moving, play idle animation
            self.animate(self.idle_frames, 200)

        # add gravity
        self.vel_y += 1
        if self.vel_y > 10:
            self.vel_y = 10
        dy += self.vel_y

        # check collision
        for tile in self.map.tile_list:
            # check for collision in x dir
            if tile[1].colliderect(
                self.rect.x + dx, self.rect.y, self.width, self.height
            ):
                dx = 0
            # check for collision in y dir
            if tile[1].colliderect(
                self.rect.x, self.rect.y + dy, self.width, self.height
            ):
                # check if below the ground
                if self.vel_y < 0:
                    dy = tile[1].bottom - self.rect.top
                    self.vel_y = 0
                # check if falling
                elif self.vel_y >= 0:
                    dy = tile[1].top - self.rect.bottom
                    self.vel_y = 0

        # update player coordinates
        self.rect.x += dx
        self.rect.y += dy

        if self.rect.bottom >= self.settings.screen_height:
            self.rect.bottom = self.settings.screen_height
            dy = 0
            # self.vel_y = 0
            self.jumped = False

    def animate(self, frames, time_delay):
        """Animate the player's frames."""
        now = pygame.time.get_ticks()
        if (
            now - self.animation_timer > time_delay
        ):  # Adjust the time between frames as needed
            self.current_frame = (self.current_frame + 1) % len(frames)
            self.image = frames[self.current_frame]
            self.animation_timer = now

    def blitme(self):
        """Draw the player at its current location."""
        # pygame.draw.rect(self.screen, (255, 255, 255), self.rect, 2)

        if self.orientation == 1:
            self.screen.blit(self.image, self.rect)

        elif self.orientation == -1:
            flipped_image = pygame.transform.flip(self.image, True, False)
            self.screen.blit(flipped_image, self.rect)
