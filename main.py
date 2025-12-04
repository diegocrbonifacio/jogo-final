import pygame
import sys
import random
import os
import sys

dirpath = os.getcwd()
sys.path.append(dirpath)

if getattr(sys, "frozen", False):
    os.chdir(sys._MEIPASS)


# --- Adicionado para compatibilidade com PyInstaller ---
def resource_path(relative_path):
    """Obtém o caminho absoluto para o recurso."""
    try:
        # Caminho criado pelo PyInstaller para arquivos temporários
        base_path = sys._MEIPASS
    except Exception:
        # Caminho normal quando não está empacotado
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Importa as classes do seu projeto
from classes.jogador import Jogador
from classes.inimigo import Inimigo
from classes.tiro import Tiro

# --- Inicialização do Pygame ---
pygame.init()
pygame.mixer.init()

# --- Configurações da Tela ---
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Battle Space")

# --- Cores ---
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# --- Fonte ---
fonte_principal = pygame.font.Font(None, 50)
fonte_pontuacao = pygame.font.Font(None, 36)
fonte_final = pygame.font.Font(None, 40)

# --- Carregar Imagens (agora usando a nova função) ---
try:
    fundo_espaco = pygame.image.load(resource_path('data/fundo_espaco.png')).convert()
except pygame.error as e:
    print(f"Erro ao carregar a imagem de fundo: {e}")
    fundo_espaco = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
    fundo_espaco.fill(PRETO)

# --- Carregar Sons (agora usando a nova função) ---
try:
    som_tiro = pygame.mixer.Sound(resource_path('data/tiro.mp3'))
    pygame.mixer.music.load(resource_path('data/musica_fundo.mp3'))
except pygame.error as e:
    print(f"Erro ao carregar arquivos de som: {e}")
    som_tiro = None

# --- Objetos do Jogo ---
jogador = Jogador(LARGURA_TELA, ALTURA_TELA)
grupo_inimigos = pygame.sprite.Group()
grupo_tiros = pygame.sprite.Group()

# --- Variáveis do Jogo ---
executando = True
estado_jogo = "jogando"
relogio = pygame.time.Clock()
pontuacao = 0
bolinhas_mortas = 0
velocidade_inimigo_base = 2

# Volume inicial
volume_musica = 0.010
volume_tiro = 0.4
if som_tiro:
    som_tiro.set_volume(volume_tiro)
if pygame.mixer.music:
    pygame.mixer.music.set_volume(volume_musica)
    pygame.mixer.music.play(-1)

# --- Funções do Jogo ---
def reiniciar_jogo():
    """Reinicia o jogo para o estado inicial."""
    global estado_jogo, pontuacao, bolinhas_mortas, velocidade_inimigo_base
    grupo_inimigos.empty()
    grupo_tiros.empty()
    jogador.rect.centerx = LARGURA_TELA / 2
    jogador.rect.centery = ALTURA_TELA / 2
    pontuacao = 0
    bolinhas_mortas = 0
    velocidade_inimigo_base = 2
    estado_jogo = "jogando"
    if pygame.mixer.music:
        pygame.mixer.music.play(-1)

# --- Laço principal do jogo ---
while executando:
    # --- Trata eventos ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False
        
        # Lógica para reiniciar o jogo com a tecla 'G'
        if estado_jogo == "game_over" and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_g:
                reiniciar_jogo()
        
        # Eventos do jogo normal
        if estado_jogo == "jogando" and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                tiro = Tiro(jogador.rect.centerx, jogador.rect.top)
                grupo_tiros.add(tiro)
                if som_tiro:
                    som_tiro.play()
            
            # Controla o volume da música com + e -
            if evento.key == pygame.K_KP_PLUS:
                volume_musica = min(1.0, volume_musica + 0.1)
                if pygame.mixer.music:
                    pygame.mixer.music.set_volume(volume_musica)
            if evento.key == pygame.K_KP_MINUS:
                volume_musica = max(0.0, volume_musica - 0.1)
                if pygame.mixer.music:
                    pygame.mixer.music.set_volume(volume_musica)

    # --- Lógica do Jogo (Estado "jogando") ---
    if estado_jogo == "jogando":
        jogador.atualizar()
        
        if random.randint(1, 60) == 1:
            novo_inimigo = Inimigo(LARGURA_TELA, ALTURA_TELA, velocidade_inimigo_base)
            grupo_inimigos.add(novo_inimigo)

        grupo_inimigos.update()
        grupo_tiros.update()

        colisoes_jogador_inimigo = pygame.sprite.spritecollide(jogador, grupo_inimigos, False)
        if colisoes_jogador_inimigo:
            estado_jogo = "game_over"
            if pygame.mixer.music:
                pygame.mixer.music.stop()

        colisoes_tiro_inimigo = pygame.sprite.groupcollide(grupo_tiros, grupo_inimigos, True, True)
        
        if colisoes_tiro_inimigo:
            for tiro, inimigos_destruidos in colisoes_tiro_inimigo.items():
                pontuacao += len(inimigos_destruidos) * 10
                bolinhas_mortas += len(inimigos_destruidos)

                if bolinhas_mortas > 0 and bolinhas_mortas % 10 == 0:
                    velocidade_inimigo_base += 0.5

    # --- Desenha na Tela ---
    tela.blit(fundo_espaco, (0, 0))

    if estado_jogo == "jogando":
        tela.blit(jogador.image, jogador.rect)
        grupo_inimigos.draw(tela)
        grupo_tiros.draw(tela)
        
        texto_pontuacao = fonte_pontuacao.render(f"Pontos: {pontuacao}", True, BRANCO)
        rect_pontuacao = texto_pontuacao.get_rect()
        rect_pontuacao.topright = (LARGURA_TELA - 10, 10)
        tela.blit(texto_pontuacao, rect_pontuacao)
    
    elif estado_jogo == "game_over":
        texto_game_over = fonte_principal.render("Fim de Jogo!", True, BRANCO)
        rect_game_over = texto_game_over.get_rect(center=(LARGURA_TELA / 2, ALTURA_TELA / 2 - 60))
        
        texto_pontuacao_final = fonte_final.render(f"Pontuação: {pontuacao}", True, BRANCO)
        rect_pontuacao_final = texto_pontuacao_final.get_rect(center=(LARGURA_TELA / 2, ALTURA_TELA / 2))
        
        texto_repetir = fonte_principal.render("Pressione a tecla G para repetir", True, BRANCO)
        rect_repetir = texto_repetir.get_rect(center=(LARGURA_TELA / 2, ALTURA_TELA / 2 + 60))
        
        tela.blit(texto_game_over, rect_game_over)
        tela.blit(texto_pontuacao_final, rect_pontuacao_final)
        tela.blit(texto_repetir, rect_repetir)

    pygame.display.flip()
    relogio.tick(60)

# --- Finaliza o Jogo ---
pygame.quit()
sys.exit()