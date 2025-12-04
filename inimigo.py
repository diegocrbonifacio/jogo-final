import pygame
import random
import math

class Inimigo(pygame.sprite.Sprite):
    def __init__(self, largura_tela, altura_tela, velocidade_base):
        super().__init__()
        
        self.raio = random.randint(10, 30)
        
        self.image = pygame.Surface((self.raio * 2, self.raio * 2), pygame.SRCALPHA)
        # Cor da bolinha agora é AMARELA
        pygame.draw.circle(self.image, (255, 255, 0), (self.raio, self.raio), self.raio)
        
        self.rect = self.image.get_rect()
        
        self.largura_tela = largura_tela
        self.altura_tela = altura_tela
        
        self.rect.x = random.randrange(largura_tela)
        self.rect.y = -self.raio
            
        self.velocidade_inimigo = random.uniform(velocidade_base, velocidade_base + 2)
        
    def update(self):
        """Move o inimigo verticalmente para baixo."""
        self.rect.y += self.velocidade_inimigo
        
        if self.rect.top > self.altura_tela:
            self.kill()