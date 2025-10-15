import pygame

class Ball:
    """Represents the game ball."""
    def __init__(self, x, y, radius, color):
        # Store initial position for resetting
        self.initial_x = x
        self.initial_y = y
        self.radius = radius
        
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
        self.color = color
        self.velocity_x = 7
        self.velocity_y = 7

    def move(self):
        """Updates the ball's position based on its velocity."""
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

    def reset(self):
        """Resets the ball to the center and reverses its direction."""
        self.rect.center = (self.initial_x, self.initial_y)
        self.velocity_x *= -1 # Serve to the other player
        self.velocity_y = 7   # Reset vertical speed

    def draw(self, screen):
        """Draws the ball on the screen."""
        pygame.draw.ellipse(screen, self.color, self.rect)