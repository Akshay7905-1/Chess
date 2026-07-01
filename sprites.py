import pygame
import os



class sprites:
    
    
    
    def load(self, name, x, y):
        try:
            if (name.startswith("w") or name.startswith("b")) and len(name) == 6:
                folder = os.path.join(self.folder, self.pieces)
                full_path = os.path.join(folder, name)
        
            else:
                full_path = os.path.join(self.folder, name)
        
            img = pygame.transform.scale(pygame.image.load(full_path).convert(), (x, y))
        
            if name.endswith(".svg") or name.endswith(".png"):
                a = img.get_at((0, 0))
                img.set_colorkey(a)
        
        except:
            img = pygame.Surface((x, y))
            img.fill((100, 100, 100))
        
        
        return img
    
    def __init__(self):
        
        self.folder = "asset"
        self.pieces = "standard"
        size = 80
    
        self.wP = self.load("wP.png", size, size)
        self.wR = self.load("wR.png", size, size)
        self.wK = self.load("wK.png", size, size)
        self.wQ = self.load("wQ.png", size, size)
        self.wN = self.load("wN.png", size, size)
        self.wB = self.load("wB.png", size, size)
        
        
        self.bP = self.load("bP.png", size, size)
        self.bR = self.load("bR.png", size, size)
        self.bK = self.load("bK.png", size, size)
        self.bQ = self.load("bQ.png", size, size)
        self.bN = self.load("bN.png", size, size)
        self.bB = self.load("bB.png", size, size)
        
        self.select = self.load("select.svg", size, size)
        self.start_bg = self.load("start_background.jpg", 720, 1400)
        
        # Bots
        
        bot_size = 120
        
        self.magnus = self.load("bots/magnus.jpeg", bot_size, bot_size)
        self.levy = self.load("bots/levy.jpeg", bot_size, bot_size)
        self.mittens = self.load("bots/mittens.jpeg", bot_size, bot_size)
        self.martin = self.load("bots/martin.jpeg", bot_size, bot_size)
        self.akshay = self.load("bots/akshay.jpeg", bot_size, bot_size)
        
        self.play_bot = self.load("play_bot.png", bot_size + 40, bot_size + 40)
        self.play_human = self.load("play_human.png", bot_size + 40, bot_size + 40)
    
    
        self.asts = {
            
            'wP' : self.wP,
            'wR' : self.wR,
            'wK' : self.wK,
            'wQ' : self.wQ,
            'wN' : self.wN,
            'wB' : self.wB,
            
            'bP' : self.bP,
            'bR' : self.bR,
            'bK' : self.bK,
            'bQ' : self.bQ,
            'bN' : self.bN,
            'bB' : self.bB,
            
            'select' : self.select,
            'start_bg' : self.start_bg,
            
            'magnus' : self.magnus,
            'martin' : self.martin,
            'mittens' : self.mittens,
            'levy' : self.levy,
            'akshay' : self.akshay,
            
            'play_human' : self.play_human,
            'play_bot' : self.play_bot,
        }
