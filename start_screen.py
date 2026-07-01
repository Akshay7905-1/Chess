import pygame

class start_screen:
    
    
    def draw(self, screen):
        
        screen.blit(self.assets["start_bg"], (0, 100))
        self.play_bot.render(self.screen)
        self.play_human.render(self.screen)
        
        if self.touched:
            if self.mrect.colliderect(self.play_human.rect):
                self.state = "play"
                self.game_type = "multiplayer"
            
            if self.mrect.colliderect(self.play_bot.rect):
                self.game_type = "singleplayer"
                self.show_bots = True
                
        if self.show_bots:
            start_screen.show_selection_screen(self)
        #screen.blit(self.assets["akshay"], (200, 500))
        
        
    def show_selection_screen(self):
        pygame.draw.rect(self.screen, (100, 100, 100), (100, 400, 550, 800))
        for bot in self.bots:
            bot.render(self.screen)
            if self.touched:
                if self.mrect.colliderect(bot.rect):
                    self.state = "play"
                    self.game_type = "singleplayer"
                    self.bot_elo = self.elo_score.get(bot.name, 1000)
        