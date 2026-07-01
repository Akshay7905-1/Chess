import pygame
import time
import sys
import chess
import engine_test
import threading

from renderer import image
from sprites import sprites
from start_screen import start_screen



class game:
    
    def __init__(self):
        pygame.init()
        
        self.display = pygame.display.set_mode((0, 0), pygame.RESIZABLE)
        
        self.width, self.height = self.display.get_size()
        
        self.screen = pygame.Surface((self.width, self.height))
        
        self.clock = pygame.time.Clock()
        
        self.state = "start"
        self.game_type = "singleplayer"
        self.turn = True
        self.player_color = False
        self.orientation = 1
        self.Engine_Thinking = False
        
        self.scale = 1
         
        sprite_loader = sprites()
        self.assets = sprite_loader.asts
        
        self.font = pygame.font.SysFont("Arial", 20)
        
        self.x, self.y = 0, 0
        self.tile_size = 85
        self.board = chess.Board("8/6P1/8/8/8/1k3K2/8/8 w - - 0 1")
        self.selected_square = None
        self.legalmoves = []
        self.bot_elo = 200
        
        self.x_margin = -60
        self.y_margin = 300
        self.selection_color = (100, 100, 100)
        
        self.start_y = 700
        
        self.mrect = pygame.Rect(-2000, -2000, 1, 1)
        self.touched = False
        
        
        
        self.reset()
        
        
        
        
        
    def run(self):
        
        while True:
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.touched = True
                    x, y = pygame.mouse.get_pos()
                    self.mrect.x = x - 5
                    self.mrect.y = y - 5
                    
                if event.type == pygame.MOUSEBUTTONUP:
                    self.touched = False
                    self.mrect.x = -2000
                    self.mrect.y = -2000
            
            if self.state == "start":
                start_screen.draw(self, self.screen)
            
            if self.state == "play":
                
                dt = self.clock.tick(60) / 1000
                
                self.screen.fill((20, 20, 20))
                
                for i, key in enumerate(self.chess_board):
                    if i % 2 == self.orientation:
                        x = self.x_margin +  key[0]*self.tile_size
                        y= self.y_margin + self.start_y -  key[1]*self.tile_size
                        
                        pygame.draw.rect(self.screen, (240, 236, 224), (x, y, self.tile_size, self.tile_size))
                        
                    else:
                        x = self.x_margin + key[0]*self.tile_size
                        y= self.y_margin  + self.start_y - key[1]*self.tile_size
                        pygame.draw.rect(self.screen, (198, 115, 45), (x, y, self.tile_size, self.tile_size))
              
              
                # Movement logic ----
                
                if self.selected_square is not None:
                    file, rank = self.selected_square
                    
                    x = self.x_margin +  file*self.tile_size
                    y= self.y_margin + self.start_y -  rank*self.tile_size
                    
                    pygame.draw.rect(self.screen, self.selection_color, (x, y, self.tile_size, self.tile_size))
                    
                    if not self.legalmoves:
                        self.get_legal_moves_for(file, rank)
                    if self.game_type == "multiplayer" or self.board.turn == self.player_color:
                        self.show_legal_moves()
                        
                    
                 
                # Drawing Logic --------
                
                for piece, x, y in self.piece_placement.values():
                    image.show(self, self.screen, piece, x, y)
                
                # Engine Logic ---
                
                if self.game_type != "multiplayer" and self.board.turn != self.player_color:
                    self.engine_move()
                   
                        
                
                
                
                # Touch logic ---
                
                if self.touched:
                    x, y = pygame.mouse.get_pos()
                    self.mrect.x = x
                    self.mrect.y = y
                    
                    for key, rect in self.rect_dict.items():
                        if self.mrect.colliderect(rect):
                            if self.selected_square is not None:
                                start = self.get_square_name(self.selected_square)
                                finish = self.get_square_name(key)
                                move = start + finish
                                move = self.check_promotion(move)
                                
                                if key == self.selected_square:
                                    self.selected_square = None
                                elif move in self.legalmoves:
                                    if self.game_type == "multiplayer" or self.board.turn == self.player_color:
                                        self.board.push_san(move)  
                                        self.update_piece_cache()
                                else:
                                    self.selected_square = key          
                            else:
                                self.selected_square = key
                            self.legalmoves = []
                            self.touched = False
                    
                # show FPS
                
                fps = str(int(self.clock.get_fps()))
                fps_surface = self.font.render(f"Fps :  {fps}", True, (255, 255, 255))
                self.screen.blit(fps_surface, (50, 100))
                
                
                #for keys in self.mov_keys_list:
                    #keys.render(self.screen)
                
            if self.scale == 1:
                self.display.blit(self.screen, (0, 0))
            else:
                scaled = pygame.transform.scale(self.screen, (int(self.width*self.scale), int(self.height*self.scale)))
                self.display.blit(scaled, (0, 0))
                    
                   
            pygame.display.flip()
                
    def reset(self):
        try:
            self.temp_grid = []
            self.piece_placement = {}
            self.update_piece_cache()
            self.rect_dict = {}
        
                    
            self.chess_board = [
    # Row 1 (Moving Up)
    (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8),
    # Row 2 (Moving Down)
    (2, 8), (2, 7), (2, 6), (2, 5), (2, 4), (2, 3), (2, 2), (2, 1),
    # Row 3 (Moving Up)
    (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8),
    # Row 4 (Moving Down)
    (4, 8), (4, 7), (4, 6), (4, 5), (4, 4), (4, 3), (4, 2), (4, 1),
    # Row 5 (Moving Up)
    (5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8),
    # Row 6 (Moving Down)
    (6, 8), (6, 7), (6, 6), (6, 5), (6, 4), (6, 3), (6, 2), (6, 1),
    # Row 7 (Moving Up)
    (7, 1), (7, 2), (7, 3), (7, 4), (7, 5), (7, 6), (7, 7), (7, 8),
    # Row 8 (Moving Down)
    (8, 8), (8, 7), (8, 6), (8, 5), (8, 4), (8, 3), (8, 2), (8, 1)
            ]
            
            for file, rank in self.chess_board:
                x = self.x_margin +  file*self.tile_size
                y= self.y_margin + self.start_y -  rank*self.tile_size
                
                rect = pygame.Rect(x, y, self.tile_size, self.tile_size)
                self.rect_dict[(file, rank)] = rect
                
             # start screen things
            

             
            self.play_bot = image(self, "play_bot", 200, 500, (500, 200))
            self.play_human = image(self, "play_human", 200, 700, (500, 200))
            
            self.akshay = image(self, "akshay", 200, 700, (120, 120)) 
            self.martin = image(self, "martin", 400, 700, (120, 120)) 
            self.magnus = image(self, "magnus", 200, 900, (120, 120)) 
            self.levy = image(self, "levy", 400, 900, (120, 120)) 
            self.mittens = image(self, "mittens", 300, 1100, (120, 120)) 
            
            self.bots = [self.akshay, self.levy, self.magnus, self.martin, self.mittens]
            
            self.elo_score = {"martin" : 1800, "akshay" : 2000, "magnus" : 200, "levy" : 800, "mittens" : 1200}
            
            self.show_bots = False


        except Exception as e:
            print(f'Error {e} ')
            
            
        
        
        
                    
    def get_legal_moves_for(self, file, rank):
        
        square = chess.square(file -1 , rank - 1)  
        if square in self.piece_placement:
            temp_legalmoves = [move for move in self.board.legal_moves if move.from_square == square]
            
            for move in temp_legalmoves:
                m = str(move)
                sqr = m.split("'")[0]
                self.legalmoves.append(sqr)                    
    
    def update_piece_cache(self):
        self.piece_placement.clear()
        piece_map = self.board.piece_map()
                
        for square, piece in piece_map.items():
                    
            rank = chess.square_rank(square) + 1
            file = chess.square_file(square) + 1
            
            piece_color ="w" if piece.color == chess.WHITE else "b"
            piece_name = piece_color + piece.symbol().upper()
                        
                        
            x = self.x_margin + file*self.tile_size
            y= self.y_margin  + self.start_y - rank*self.tile_size 
            
            self.piece_placement[square] = (piece_name, x, y)
        
        
    def show_legal_moves(self):
        for move in self.legalmoves:
            
            sqr = move
            sqr = sqr[2 :4]
            
            sqr_no = chess.parse_square(sqr)
            rank = chess.square_rank(sqr_no) + 1
            file = chess.square_file(sqr_no) + 1 
            x = self.x_margin +  file*self.tile_size
            y= self.y_margin + self.start_y -  rank*self.tile_size
            
            try:
                image.show(self, self.screen, "select", x, y)
            except:
                pygame.draw.rect(self.screen, self.selection_color, (x, y, self.tile_size, self.tile_size))
            
    def get_square_name(self, tile):
        file = tile[0]
        rank = tile[1]
        square = chess.square(file - 1, rank - 1) 
        name = chess.square_name(square)
        return name
    
    def engine_move(self):
        if not self.Engine_Thinking:
            self.Engine_Thinking = True
            fen = self.board.fen()
            
            threading.Thread(target = self.seperate_engine_calc, args = (fen, ), daemon = True ).start()
        
    def check_promotion(self, move):
        square = chess.square(self.selected_square[0] - 1  , self.selected_square[1] -1)
        piece = self.piece_placement.get(square, (1, 1))[0]
        
        if ("1" in move or "8" in move) and (piece == "wP" or piece == "bP"):
            move += "q"
        return move
        
    def seperate_engine_calc(self, fen):
        move = engine_test.get_ranked_moves(fen, 1000, 10)
        
        length = len(move)
        if length < 1:
            self.state = "end_screen"
            self.Engine_Thinking = False
            return
        
        #percentage = self.bot_elo // 20
        #move_number = int((length * percentage) / 100)
        
        max_index = length - 1
        factor = max(0, min(100, (2000 - self.bot_elo) // 20))
        
        move_number = int((max_index * factor) / 100)
        self.board.push_san(move[-move_number])
        self.update_piece_cache()
        
        self.Engine_Thinking = False

if __name__ == "__main__":
    game().run()