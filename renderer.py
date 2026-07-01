import pygame
import random


class image:
    
    
    ghosts = ["red", "green", "blue", "orange", "pink"]
    
    
    def __init__(self, game, name, x, y, size):
        
        self.game = game
        self.x, self.y = x, y
        self.size = size
        self.name = name
        
        
        self.rect = pygame.Rect(x, y, size[0], size[1])
            
        
        
    def render(self, surface):
        sprite = self.game.assets[self.name]
        surface.blit(sprite, (self.rect.x, self.rect.y))
        
    def show(game, surface, name, x, y):
        sprite = game.assets[name]
         
        surface.blit(sprite, (x, y))
        
        
        
    