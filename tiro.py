import pygame

class Tiro(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.raio = 5
        self.image = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
        # Cor do tiro agora é VERMELHA
        pygame.draw.circle(self.image, (255, 0, 0), (self.raio, self.raio), self.raio)
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        
        self.velocidade = 10

    def update(self):
        """Move o tiro para cima na tela."""
        self.rect.y -= self.velocidade
        
        if self.rect.bottom < 0:
            self.kill()