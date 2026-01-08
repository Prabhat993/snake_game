import pygame
import random
from src.constants import *

class UIManager:
    def __init__(self, surface):
        self.surface = surface
        try:
            self.font_title = pygame.font.SysFont(FONT_MAIN, FONT_SIZE_TITLE, bold=True)
            self.font_menu = pygame.font.SysFont(FONT_MAIN, FONT_SIZE_MENU)
            self.font_hud = pygame.font.SysFont(FONT_MAIN, FONT_SIZE_HUD)
        except:
            self.font_title = pygame.font.SysFont("arial", FONT_SIZE_TITLE, bold=True)
            self.font_menu = pygame.font.SysFont("arial", FONT_SIZE_MENU)
            self.font_hud = pygame.font.SysFont("arial", FONT_SIZE_HUD)
            
        self.particles = []

    def draw_text_centered(self, text, font, color, y_offset=0, shadow=True):
        if shadow:
            shadow_srf = font.render(text, True, (0, 0, 0))
            shadow_rect = shadow_srf.get_rect(center=(self.surface.get_width() // 2 + 2, self.surface.get_height() // 2 + y_offset + 2))
            self.surface.blit(shadow_srf, shadow_rect)
            
        text_srf = font.render(text, True, color)
        text_rect = text_srf.get_rect(center=(self.surface.get_width() // 2, self.surface.get_height() // 2 + y_offset))
        self.surface.blit(text_srf, text_rect)

    def draw_main_menu(self):
        overlay = pygame.Surface(self.surface.get_size())
        overlay.fill((0, 0, 0))
        overlay.set_alpha(150)
        self.surface.blit(overlay, (0, 0))

        self.draw_text_centered("SNAKE EVOLVED", self.font_title, COLOR_SNAKE_HEAD, -150)
        self.draw_text_centered("Press [ENTER] to Play", self.font_menu, COLOR_TEXT_WHITE, 0)
        self.draw_text_centered("Press [I] for Instructions", self.font_menu, COLOR_TEXT_WHITE, 60)
        self.draw_text_centered("Press [ESC] to Quit", self.font_menu, COLOR_TEXT_WHITE, 120)

    def draw_game_over(self, score, high_score):
        overlay = pygame.Surface(self.surface.get_size())
        overlay.fill((50, 0, 0))
        overlay.set_alpha(200)
        self.surface.blit(overlay, (0, 0))

        self.draw_text_centered("GAME OVER", self.font_title, COLOR_FOOD, -100)
        self.draw_text_centered(f"Score: {score}", self.font_menu, COLOR_TEXT_WHITE, 0)
        self.draw_text_centered(f"High Score: {high_score}", self.font_menu, COLOR_TEXT_HIGHLIGHT, 60)
        self.draw_text_centered("Press [R] to Restart", self.font_menu, COLOR_TEXT_WHITE, 150)

    def draw_pause_menu(self):
        overlay = pygame.Surface(self.surface.get_size())
        overlay.fill((0, 0, 0))
        overlay.set_alpha(100)
        self.surface.blit(overlay, (0, 0))
        self.draw_text_centered("PAUSED", self.font_title, COLOR_TEXT_WHITE, 0)

    def draw_level_up(self, level):
        overlay = pygame.Surface(self.surface.get_size())
        overlay.fill((0, 50, 0))
        overlay.set_alpha(150)
        self.surface.blit(overlay, (0, 0))
        self.draw_text_centered(f"LEVEL {level}", self.font_title, COLOR_TEXT_HIGHLIGHT, 0)

    def draw_hud(self, score, high_score, level):
        # Draw top bar background
        pygame.draw.rect(self.surface, (0, 0, 0, 100), (0, 0, self.surface.get_width(), 40))
        
        score_text = self.font_hud.render(f"Score: {score}", True, COLOR_TEXT_WHITE)
        high_score_text = self.font_hud.render(f"High Score: {high_score}", True, COLOR_TEXT_HIGHLIGHT)
        level_text = self.font_hud.render(f"Level: {level}", True, COLOR_TEXT_WHITE)

        self.surface.blit(score_text, (20, 10))
        self.surface.blit(high_score_text, (self.surface.get_width() // 2 - high_score_text.get_width() // 2, 10))
        self.surface.blit(level_text, (self.surface.get_width() - level_text.get_width() - 20, 10))

    def draw_instructions(self):
        self.surface.fill(COLOR_BG_DARK)
        self.draw_text_centered("INSTRUCTIONS", self.font_title, COLOR_SNAKE_HEAD, -200)
        
        # Multiline instructions
        lines = [
            "Use Arrow Keys or WASD to move",
            "Eat RED food to grow and score points",
            "Avoid walls, your own tail, and obstacles (Grey)",
            "Level up by reaching target scores",
            "Level 3 is endless survival!",
            "",
            "Press [ESC] to return"
        ]
        
        start_y = -50
        for line in lines:
            self.draw_text_centered(line, self.font_hud, COLOR_TEXT_WHITE, start_y)
            start_y += 35

    def add_particle(self, pos, color):
        # Create a simple explosion of particles
        for _ in range(10):
            velocity = [random.uniform(-2, 2), random.uniform(-2, 2)]
            self.particles.append({'pos': list(pos), 'vel': velocity, 'life': 30, 'color': color})

    def update_draw_particles(self):
        for p in self.particles[:]:
            p['pos'][0] += p['vel'][0]
            p['pos'][1] += p['vel'][1]
            p['life'] -= 1
            if p['life'] <= 0:
                self.particles.remove(p)
                continue
            
            alpha = int((p['life'] / 30) * 255)
            s = pygame.Surface((4, 4), pygame.SRCALPHA)
            pygame.draw.circle(s, (*p['color'], alpha), (2, 2), 2)
            self.surface.blit(s, p['pos'])
