import pygame
import sys
import os
from src.constants import *
from src.game_objects import Snake, Food, Obstacle
from src.ui_manager import UIManager
from src.utils import create_gradient_surface, draw_grid

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((INITIAL_SCREEN_WIDTH, INITIAL_SCREEN_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("Snake Evolved")
        self.clock = pygame.time.Clock()
        
        self.ui_manager = UIManager(self.screen)
        self.bg_surface = create_gradient_surface(INITIAL_SCREEN_WIDTH, INITIAL_SCREEN_HEIGHT, COLOR_BG_DARK, COLOR_BG_LIGHT)
        
        self.high_score = self.load_high_score()
        self.state = "MENU" # MENU, PLAYING, PAUSED, GAME_OVER, INSTRUCTIONS, LEVEL_TRANSITION
        
        self.reset_game()

    def reset_game(self):
        self.score = 0
        self.level = 1
        self.grid_width = self.screen.get_width() // GRID_SIZE
        self.grid_height = self.screen.get_height() // GRID_SIZE
        
        self.snake = Snake(start_pos=(self.grid_width // 2, self.grid_height // 2))
        self.food = Food()
        self.obstacle = Obstacle(self.level)
        self.obstacle.generate(self.grid_width, self.grid_height, self.snake.body[0])
        self.food.spawn(self.grid_width, self.grid_height, self.snake.body, self.obstacle.blocks)
        
        self.level_transition_timer = 0

    def load_high_score(self):
        try:
            if os.path.exists("highscore.txt"):
                with open("highscore.txt", "r") as f:
                    return int(f.read().strip())
        except:
            pass
        return 0

    def save_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("highscore.txt", "w") as f:
                f.write(str(self.high_score))

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.VIDEORESIZE:
                self.bg_surface = create_gradient_surface(event.w, event.h, COLOR_BG_DARK, COLOR_BG_LIGHT)
                self.grid_width = event.w // GRID_SIZE
                self.grid_height = event.h // GRID_SIZE
                self.ui_manager.surface = self.screen # Update UI surface reference
            
            if event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    if event.key == pygame.K_RETURN:
                        self.state = "PLAYING"
                        self.reset_game()
                    elif event.key == pygame.K_i:
                        self.state = "INSTRUCTIONS"
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

                elif self.state == "INSTRUCTIONS":
                    if event.key == pygame.K_ESCAPE:
                        self.state = "MENU"

                elif self.state == "PLAYING":
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.set_direction(pygame.Vector2(0, -1))
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.set_direction(pygame.Vector2(0, 1))
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.set_direction(pygame.Vector2(-1, 0))
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.set_direction(pygame.Vector2(1, 0))
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "PAUSED"
                    elif event.key == pygame.K_l: # Debug level skip
                        self.level_up()

                elif self.state == "PAUSED":
                    if event.key == pygame.K_r:
                        self.state = "PLAYING"
                        self.reset_game()
                    elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                    elif event.key == pygame.K_SPACE or event.key == pygame.K_RETURN: # Resume
                         self.state = "PLAYING"

                elif self.state == "GAME_OVER":
                    if event.key == pygame.K_r:
                        self.state = "PLAYING"
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"

    def level_up(self):
        if self.level < 3:
            self.level += 1
            self.state = "LEVEL_TRANSITION"
            self.level_transition_timer = 60 # Frames to show level screen
            
            # Regenerate obstacles for new level
            self.obstacle.level = self.level
            self.obstacle.generate(self.grid_width, self.grid_height, self.snake.body[0])
            # Respawn food just in case
            self.food.spawn(self.grid_width, self.grid_height, self.snake.body, self.obstacle.blocks)
            
            # Change snake color slightly
            if self.level == 2:
                self.snake.skin_color = (50, 200, 200) # Cyan-ish
            elif self.level == 3:
                self.snake.skin_color = (200, 50, 200) # Purple-ish

    def update(self):
        if self.state == "PLAYING":
            # Speed control based on level
            current_config = LEVEL_CONFIG.get(self.level, LEVEL_CONFIG[3])
            speed = current_config['speed']
            
            # Since pygame clock tick is 60, we need to limit movement updates based on speed
            # Logic: Only move snake every (60 / speed) frames?
            # Better: Use integer accumulation or just standard pygame timer logic?
            # Let's use simple frame modulus for grid games
            
            # Actually, let's decouple logic update from draw rate
            # We already have clock.tick(FPS)
            pass

    def run(self):
        update_counter = 0
        
        while True:
            self.handle_input()
            
            current_config = LEVEL_CONFIG.get(self.level, LEVEL_CONFIG[3])
            
            if self.state == "PLAYING":
                update_counter += 1
                move_threshold = 60 // current_config['speed']
                if move_threshold < 1: move_threshold = 1
                
                if update_counter >= move_threshold:
                    update_counter = 0
                    self.snake.move()
                    
                    # Logic: Collisions
                    if self.snake.check_collision(self.grid_width, self.grid_height):
                        self.save_high_score()
                        self.state = "GAME_OVER"
                    
                    if self.obstacle.level > 1 and self.obstacle.blocks:
                        if any(block == self.snake.body[0] for block in self.obstacle.blocks):
                             self.save_high_score()
                             self.state = "GAME_OVER"
                    
                    # Logic: Eat Food
                    if self.snake.body[0] == self.food.pos:
                        self.snake.grow()
                        self.score += current_config['food_score']
                        self.ui_manager.add_particle((self.food.pos.x * GRID_SIZE + GRID_SIZE//2, self.food.pos.y * GRID_SIZE + GRID_SIZE//2), COLOR_FOOD)
                        
                        # Check Level Up
                        if self.score >= current_config['target_score'] and self.level < 3:
                            self.level_up()
                        
                        self.food.spawn(self.grid_width, self.grid_height, self.snake.body, self.obstacle.blocks)

                # Update obstacles (Level 3 moving)
                if self.level == 3 and update_counter % 5 == 0: # Slower update for obstacles inside fast snake loop? handled in int self
                    self.obstacle.update()

            elif self.state == "LEVEL_TRANSITION":
                self.level_transition_timer -= 1
                if self.level_transition_timer <= 0:
                    self.state = "PLAYING"

            # DRAWING
            self.screen.blit(self.bg_surface, (0, 0))
            draw_grid(self.screen)
            
            if self.state == "MENU":
                self.ui_manager.draw_main_menu()
            elif self.state == "INSTRUCTIONS":
                self.ui_manager.draw_instructions()
            else:
                # Draw Game Objects
                self.food.draw(self.screen)
                self.obstacle.draw(self.screen)
                self.snake.draw(self.screen)
                self.ui_manager.update_draw_particles()
                self.ui_manager.draw_hud(self.score, self.high_score, self.level)
                
                if self.state == "GAME_OVER":
                    self.ui_manager.draw_game_over(self.score, self.high_score)
                elif self.state == "PAUSED":
                    self.ui_manager.draw_pause_menu()
                elif self.state == "LEVEL_TRANSITION":
                    self.ui_manager.draw_level_up(self.level)

            pygame.display.flip()
            self.clock.tick(FPS)
