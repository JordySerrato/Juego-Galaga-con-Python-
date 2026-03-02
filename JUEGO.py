import pygame
import pygame.mixer
from pygame.locals import *
import sys
import random

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Galaga Peruano...!!!")
fondo = pygame.image.load("Galaxia.png")
nave1 = pygame.image.load("jet1.png")
PosX = 250
PosY = 500
velocidad = 10
nave2 = pygame.image.load("Nodriza.png")
pxnod = 20
pynod = 20
proy = pygame.image.load("bala.png")
expt = pygame.image.load("explota.png")
pxnod = 20
pynod = 20
reloj = pygame.time.Clock()

# Carga de música y configuración de variables
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.play(-1)

# Carga de efectos de sonido
explosion_sound = pygame.mixer.Sound("explosion.mp3")

swBal = False
ejecuta = True
juego_iniciado = False
pausa = False

# Configuración de fuente y variables de puntaje y vidas
font = pygame.font.SysFont(None, 36)
puntaje = 0
vidas = 3

# Lista de nodrizas en pantalla
nodrizas = []

# Lista de balas de nodriza
balas_nodriza = []

# Función para generar una nueva nodriza
def generar_nodriza():
    x = random.randint(20, 580)
    y = random.randint(-100, -50)
    nodrizas.append([x, y])

# Función para crear una bala de nodriza
def crear_bala_nodriza(x, y):
    balas_nodriza.append([x, y])

# Función para mostrar el mensaje de Game Over
def mostrar_game_over():
    text_game_over = font.render("¡Game Over!", True, (255, 255, 255))
    screen.blit(text_game_over, (220, 300))
    pygame.display.update()
    pygame.time.wait(2000)

# Bucle principal del juego
while ejecuta:
    screen.blit(fondo, (0, 0))

    for evento in pygame.event.get():
        if evento.type == QUIT:
            ejecuta = False
        elif evento.type == MOUSEBUTTONDOWN:
            ejecuta = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == K_RETURN and not juego_iniciado:
                juego_iniciado = True
                vidas = 3
                puntaje = 0
                nodrizas.clear()
                balas_nodriza.clear()
            elif evento.key == K_ESCAPE:
                pausa = not pausa
                if pausa:
                    pygame.mixer.music.pause()
                else:
                    pygame.mixer.music.unpause()

    if not ejecuta:
        break

    if not juego_iniciado:
        text = font.render("Presiona Enter para comenzar", True, (255, 255, 255))
        screen.blit(text, (150, 300))
        pygame.display.update()
        continue

    if vidas <= 0:
        explosion_sound.play()  # Reproducir sonido de explosión cuando se acaben las vidas
        screen.blit(expt, (PosX, PosY))
        mostrar_game_over()
        juego_iniciado = False
        continue

    screen.blit(nave1, (PosX, PosY))

    for nodriza in nodrizas:
        screen.blit(nave2, nodriza)
        nodriza[1] += 1
        if nodriza[1] > 600:
            nodrizas.remove(nodriza)

    for bala_nodriza in balas_nodriza:
        bala_nodriza[1] += 3
        screen.blit(proy, (bala_nodriza[0], bala_nodriza[1]))
        if bala_nodriza[1] > 600:
            balas_nodriza.remove(bala_nodriza)

    keys = pygame.key.get_pressed()
    if keys[K_RIGHT]:
        PosX = PosX + velocidad
        if PosX > 500:
            PosX = 20
    elif keys[K_LEFT]:
        PosX = PosX - velocidad
        if PosX < 20:
            PosX = 500
    elif keys[K_DOWN]:
        PosY += velocidad
        if PosY > 500:
            PosY = 20
    elif keys[K_UP]:
        PosY = PosY - velocidad
        if PosY < 20:
            PosY = 500
    elif keys[K_SPACE]:
        if not swBal:
            yb = PosY - 20
            xb = PosX + 25
            swBal = True

    if swBal:
        yb = yb - 6
        screen.blit(proy, (xb, yb))
        if yb < 0:
            swBal = False
        for nodriza in nodrizas:
            if nodriza[0] - 35 <= xb <= nodriza[0] + 35 and nodriza[1] - 35 <= yb <= nodriza[1] + 35:
                explosion_sound.play()  # Reproducir sonido de explosión cuando se impacte a una nodriza
                screen.blit(expt, (nodriza[0], nodriza[1]))
                puntaje += 1
                nodrizas.remove(nodriza)
                swBal = False

    while len(nodrizas) < 5:
        generar_nodriza()

    for nodriza in nodrizas:
        if random.randint(0, 1000) < 5:
            crear_bala_nodriza(nodriza[0] + 20, nodriza[1] + 40)

    for bala_nodriza in balas_nodriza:
        if PosX <= bala_nodriza[0] <= PosX + 50 and PosY <= bala_nodriza[1] <= PosY + 50:
            vidas -= 1
            balas_nodriza.remove(bala_nodriza)

    puntaje_text = font.render("Puntaje: " + str(puntaje), True, (255, 255, 255))
    vidas_text = font.render("Vidas: " + str(vidas), True, (255, 255, 255))
    screen.blit(puntaje_text, (10, 10))
    screen.blit(vidas_text, (10, 50))

    pygame.display.update()
    reloj.tick(60)

pygame.quit()
sys.exit()
