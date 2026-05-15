import pygame

class Dice:
    def __init__(self, x, y):
        self.value = 1
        self.rect = pygame.Rect(x, y, 60, 60)
        
    def draw(self, screen, dice_images):
        img = dice_images[self.value]

        # if self.held:
        #     # leicht abdunkeln wenn gehalten
        #     img = img.copy()
        #     img.fill((150, 150, 150, 100), special_flags=pygame.BLEND_RGBA_MULT)

        screen.blit(img, self.rect.topleft)
    
    def roll():
        pass