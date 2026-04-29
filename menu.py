import pygame

class Menu:
    def __init__(self, window):
        self.window = window
        self.player_amount = 2
        
        self.title_font = pygame.font.SysFont(None, 70)
        self.font = pygame.font.SysFont(None, 40)
        
    def draw_text(self, text, x, y, font, color=(255, 255, 255)):
        """Draws text"""
        text_surface = font.render(text, True, color)
        self.window.blit(text_surface, (x, y))
        
    def handle_event(self, event):
        """Handles input for selecting player amount"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.reduce_player_amount()

            elif event.key == pygame.K_RIGHT:
                self.raise_player_amount()
        
    def draw(self):
        window = self.window
        window.fill((30, 30, 30))
        
        self.draw_text("Kniffel", 350, 80, self.title_font)
        self.draw_text(f"Spieleranzahl: {self.player_amount}", 310, 220, self.font)
        self.draw_text("Pfeil links / rechts: Anzahl ändern", 220, 310, self.font)
        self.draw_text("Enter: weiter zur Namenseingabe", 230, 370, self.font)
        
    def reduce_player_amount(self):
        self.player_amount = max(1, self.player_amount - 1)
        
    def raise_player_amount(self):
        self.player_amount = min(6, self.player_amount + 1)
        
    def get_player_amount(self):
        return self.player_amount

    def draw_text(self, text, x, y, font, color=(255, 255, 255)):
        text_surface = font.render(text, True, color)
        self.window.blit(text_surface, (x, y))