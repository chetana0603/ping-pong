import pygame
from game.paddle import Paddle
from game.ball import Ball

# --- Constants ---
WHITE = (255, 255, 255)
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 90
BALL_RADIUS = 10
WINNING_SCORE = 5

class GameEngine:
    """Manages the overall game state and logic."""
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.game_state = "PLAYING" # Can be "PLAYING" or "GAME_OVER"
        self.winner = None

        # Game Objects
        self.player = Paddle(10, height // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT, WHITE)
        self.ai = Paddle(width - 10 - PADDLE_WIDTH, height // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT, WHITE)
        self.ball = Ball(width // 2, height // 2, BALL_RADIUS, WHITE)
        
        # Scoring and Text
        self.player_score = 0
        self.ai_score = 0
        self.score_font = pygame.font.Font(None, 74)
        self.game_over_font = pygame.font.Font(None, 50)
        
        # --- Task 4: Load Sound Effects ---
        # NOTE: Assumes you have a folder named 'assets' with these .wav files
        self.paddle_hit_sound = pygame.mixer.Sound("assets/paddle_hit.mp3")
        self.wall_bounce_sound = pygame.mixer.Sound("assets/wall_bounce.mp3")
        self.score_sound = pygame.mixer.Sound("assets/score.mp3")

    def handle_input(self):
        """Handles keyboard input for paddle movement."""
        if self.game_state != "PLAYING":
            return
            
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(up=True, screen_height=self.height)
        if keys[pygame.K_s]:
            self.player.move(up=False, screen_height=self.height)

    def update(self):
        """Updates all game objects and handles game state."""
        if self.game_state != "PLAYING":
            return
            
        self.ball.move()
        self.ai.ai_move(self.ball.rect, self.height)
        self._handle_collisions()
        self._handle_scoring()
        self._check_game_over()

    def _handle_collisions(self):
        # Collision with top and bottom walls
        if self.ball.rect.top <= 0 or self.ball.rect.bottom >= self.height:
            self.ball.velocity_y *= -1
            self.wall_bounce_sound.play() # Play wall bounce sound

        # --- Task 1: Refined Ball Collision Logic ---
        # Player Paddle (Left)
        if self.ball.rect.colliderect(self.player.rect) and self.ball.velocity_x < 0:
            self.ball.velocity_x *= -1
            self.ball.rect.left = self.player.rect.right # Reposition ball
            self.paddle_hit_sound.play() # Play paddle hit sound

        # AI Paddle (Right)
        if self.ball.rect.colliderect(self.ai.rect) and self.ball.velocity_x > 0:
            self.ball.velocity_x *= -1
            self.ball.rect.right = self.ai.rect.left # Reposition ball
            self.paddle_hit_sound.play() # Play paddle hit sound
            
    def _handle_scoring(self):
        if self.ball.rect.left <= 0:
            self.ai_score += 1
            self.score_sound.play()
            self.ball.reset()
        elif self.ball.rect.right >= self.width:
            self.player_score += 1
            self.score_sound.play()
            self.ball.reset()
    
    def _check_game_over(self):
        """--- Task 2: Check for a winner ---"""
        if self.player_score >= WINNING_SCORE:
            self.winner = "Player Wins!"
            self.game_state = "GAME_OVER"
        elif self.ai_score >= WINNING_SCORE:
            self.winner = "AI Wins!"
            self.game_state = "GAME_OVER"

    def reset_game(self):
        """--- Task 3: Reset the game for a new match ---"""
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.winner = None
        self.game_state = "PLAYING"

    def render(self, screen):
        """Draws all game objects to the screen."""
        if self.game_state == "GAME_OVER":
            self._draw_game_over(screen)
        else:
            self._draw_gameplay(screen)

    def _draw_gameplay(self, screen):
        # Draw game elements
        self.player.draw(screen)
        self.ai.draw(screen)
        self.ball.draw(screen)
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Draw scores
        player_text = self.score_font.render(str(self.player_score), True, WHITE)
        screen.blit(player_text, (self.width // 4 - player_text.get_width() // 2, 20))
        ai_text = self.score_font.render(str(self.ai_score), True, WHITE)
        screen.blit(ai_text, (self.width * 3 // 4 - ai_text.get_width() // 2, 20))

    def _draw_game_over(self, screen):
        if self.winner:
            text = self.game_over_font.render(self.winner, True, WHITE)
            text_rect = text.get_rect(center=(self.width / 2, self.height / 2 - 40))
            screen.blit(text, text_rect)
        
        # Display replay instructions
        replay_font = pygame.font.Font(None, 36)
        replay_text = replay_font.render("Press 'R' to Play Again or 'ESC' to Quit", True, WHITE)
        replay_rect = replay_text.get_rect(center=(self.width / 2, self.height / 2 + 20))
        screen.blit(replay_text, replay_rect)