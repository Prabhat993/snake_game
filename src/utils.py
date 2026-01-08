import pygame
import math

from src.constants import *

def draw_grid(surface):
    width = surface.get_width()
    height = surface.get_height()
    
    for x in range(0, width, GRID_SIZE):
        pygame.draw.line(surface, COLOR_GRID, (x, 0), (x, height))
    for y in range(0, height, GRID_SIZE):
        pygame.draw.line(surface, COLOR_GRID, (0, y), (width, y))
    
    # Draw Border
    pygame.draw.rect(surface, COLOR_WALL, (0, 0, width, height), 2)

def draw_rounded_rect(surface, color, rect, radius=0.4):
    """
    Draw a rectangle with rounded corners using the radius ratio (0.0 to 0.5 of width/height).
    """
    rect = pygame.Rect(rect)
    color = pygame.Color(*color)
    alpha = color.a
    color.a = 0
    pos = rect.topleft
    rect.topleft = 0,0
    rectangle = pygame.Surface(rect.size,pygame.SRCALPHA)

    circle = pygame.Surface([min(rect.size)*3]*2,pygame.SRCALPHA)
    pygame.draw.ellipse(circle,(0,0,0),circle.get_rect(),0)
    circle = pygame.transform.smoothscale(circle,[int(min(rect.size)*radius)]*2)

    radius = rectangle.blit(circle,(0,0))
    radius.bottomright = rect.bottomright
    rectangle.blit(circle,radius)
    radius.topright = rect.topright
    rectangle.blit(circle,radius)
    radius.bottomleft = rect.bottomleft
    rectangle.blit(circle,radius)

    rectangle.fill((0,0,0),rect.inflate(-radius.w,0))
    rectangle.fill((0,0,0),rect.inflate(0,-radius.h))

    rectangle.fill(color,special_flags=pygame.BLEND_RGBA_MAX)
    rectangle.fill((255,255,255,alpha),special_flags=pygame.BLEND_RGBA_MIN)

    return surface.blit(rectangle,pos)

def create_gradient_surface(width, height, top_color, bottom_color):
    """
    Creates a vertical gradient surface.
    """
    surface = pygame.Surface((width, height))
    for y in range(height):
        ratio = y / height
        r = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
        g = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
        b = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (width, y))
    return surface

def get_neighbors(pos):
    """Return 4 grid neighbors of a tuple position."""
    x, y = pos
    return [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
