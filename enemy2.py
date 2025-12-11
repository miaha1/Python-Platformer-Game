""" enemy"""
import sys
import pygame
from pygame.sprite import Sprite


class Enemy2(Sprite):
    """Enemy class"""

    def __init__(self, ai_game):
        super().__init__()

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Walking sprites
        self.walking_frames = self.load_sprites("robot/walking", 5)
        self.walking_frames = [
            pygame.transform.scale(frame, (65, 65)) for frame in self.walking_frames
        ]

        self.turning_frames = self.load_sprites("robot/turn", 7)
        self.turning_frames = [
            pygame.transform.scale(frame, (65, 65)) for frame in self.turning_frames
        ]

        self.current_frame = 0
        self.image = self.walking_frames[self.current_frame]
        self.rect = (self.image.get_rect()).inflate(-15, -1.5)

        self.rect.topright = (500, 480)

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.speed = 1  # walking speed
        self.moving_right = True
        self.moving_left = False

        self.orientation = 0
        # Animation timer
        self.animation_timer = pygame.time.get_ticks()
        self.turning_animation_played = False

    def update(self):
        # print("Current position:", self.rect.right)
        if self.moving_right:
            self.x += self.speed
            # walk left if hit the screen
            if self.rect.right >= self.screen_rect.right - 400:
                self.moving_right = False
                self.moving_left = True

            self.animate(self.walking_frames, 100)

        elif self.moving_left:
            self.x -= self.speed
            # change to right if hit
            if self.rect.left <= self.screen_rect.left + 300:
                self.moving_left = False
                self.moving_right = True

            self.animate(self.turning_frames, 100)

        self.rect.x = self.x

    def animate(self, frames, time_delay):
        """Animate the enemy's frames."""
        now = pygame.time.get_ticks()
        if now - self.animation_timer > time_delay:
            self.current_frame = (self.current_frame + 1) % len(frames)
            self.image = frames[self.current_frame]
            self.animation_timer = now

    def load_sprites(self, path, num_sprites):
        """load the images"""
        sprites = []
        for i in range(num_sprites):
            path_name = f"{path}00{i}.png"
            image = pygame.image.load(path_name)
            sprites.append(image)
        return sprites

    def blitme(self):
        """Draw the enemy at its current location."""
        # smaller_rect = self.rect.inflate(-27,-1.5)
        self.screen.blit(self.image, self.rect)
        # pygame.draw.rect(self.screen, (255, 255, 255), self.rect, 2)
