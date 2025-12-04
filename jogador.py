import pygame

class Jogador(pygame.sprite.Sprite):
    def __init__(self, largura_tela, altura_tela):
        super().__init__()
        
        # Corrigido para .jpeg
        self.image = pygame.image.load('data/nave.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (120, 120))
        
        self.rect = self.image.get_rect() 
        
        self.rect.centerx = largura_tela / 2
        self.rect.centery = altura_tela / 2
        
        self.velocidade = 5 # muda a velocidade, 3 é a minina que da para jogar
        self.largura_tela = largura_tela
        self.altura_tela = altura_tela

    def atualizar(self):
        teclas = pygame.key.get_pressed()
        
        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            self.rect.y -= self.velocidade
        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            self.rect.y += self.velocidade

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            self.rect.x -= self.velocidade
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            self.rect.x += self.velocidade

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > self.altura_tela:
            self.rect.bottom = self.altura_tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > self.largura_tela:
            self.rect.right = self.largura_tela