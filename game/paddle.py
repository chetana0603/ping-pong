import pygame

class Paddle:
    """Represents a player's or AI's paddle."""
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.speed = 6

    def move(self, up=True, screen_height=600):
        """Moves the player's paddle up or down."""
        if up:
            self.rect.y -= self.speed
        else:
            self.rect.y += self.speed
        # Prevent paddle from moving off-screen
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

    def ai_move(self, ball_rect, screen_height):
        """A simple AI to track the ball's y-position."""
        if self.rect.centery < ball_rect.centery:
            self.rect.y += self.speed
        if self.rect.centery > ball_rect.centery:
            self.rect.y -= self.speed
        # Prevent AI paddle from moving off-screen
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

    def draw(self, screen):
        """Draws the paddle on the screen."""
        pygame.draw.rect(screen, self.color, self.rect)