import pygame
import pygame.mixer
from pygame.locals import *
import sys
import random

# Inicialización de Pygame y configuración de la pantalla
pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Galaga Peruano...!!!")

# Carga de imágenes
fondo = pygame.image.load("Galaxia.png")
nave1 = pygame.image.load("jet1.png")
nave2 = pygame.image.load("Nodriza.png")
proy = pygame.image.load("bala.png")
expt = pygame.image.load("explota.png")

# Definición de variables de posición y velocidad
PosX = 250
PosY = 500
velocidad = 10
pxnod = 20
pynod = 20

# Configuración del reloj para controlar la velocidad del juego
reloj = pygame.time.Clock()

# Carga de música y efectos de sonido
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.play(-1)
Explosion_sound = pygame.mixer.Sound("Explosion.mp3")

# Variables de estado del juego
swBal = False
ejecuta = True
juego_iniciado = False
pausa = False

# Configuración de fuente y variables de puntaje y vidas
font = pygame.font.SysFont(None, 36)
puntaje = 0
vidas = 3

# Listas para almacenar nodrizas y balas de nodrizas
nodrizas = []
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

# Define el botón de pausa
boton_pausa = pygame.Rect(520, 10, 70, 30)

# Bucle principal del juego
while ejecuta:
    screen.blit(fondo, (0, 0))

    # Manejo de eventos
    for evento in pygame.event.get():
        if evento.type == QUIT:
            ejecuta = False
        elif evento.type == MOUSEBUTTONDOWN:
            if boton_pausa.collidepoint(evento.pos):
                pausa = not pausa
                if pausa:
                    pygame.mixer.music.pause()
                else:
                    pygame.mixer.music.unpause()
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

    # Comienza el juego si se ha presionado Enter y no ha iniciado
    if not juego_iniciado:
        text = font.render("Presiona Enter para comenzar", True, (255, 255, 255))
        screen.blit(text, (150, 300))
        pygame.display.update()
        continue

    # Manejo del Game Over
    if vidas <= 0:
        Explosion_sound.play()
        screen.blit(expt, (PosX, PosY))
        mostrar_game_over()
        juego_iniciado = False
        continue

    # Juego en pausa
    if pausa:
        text_pausa = font.render("PAUSA", True, (255, 255, 255))
        screen.blit(text_pausa, (250, 300))
        pygame.display.update()
        continue

    # Dibujo de la nave del jugador
    screen.blit(nave1, (PosX, PosY))

    # Dibujo y movimiento de las nodrizas
    for nodriza in nodrizas:
        screen.blit(nave2, nodriza)
        nodriza[1] += 1
        if nodriza[1] > 600:
            nodrizas.remove(nodriza)

    # Dibujo y movimiento de las balas de nodrizas
    for bala_nodriza in balas_nodriza:
        bala_nodriza[1] += 3
        screen.blit(proy, (bala_nodriza[0], bala_nodriza[1]))
        if bala_nodriza[1] > 600:
            balas_nodriza.remove(bala_nodriza)

    # Control del movimiento de la nave del jugador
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

    # Lógica de las balas del jugador
    if swBal:
        yb = yb - 6
        screen.blit(proy, (xb, yb))
        if yb < 0:
            swBal = False
        for nodriza in nodrizas:
            if nodriza[0] - 35 <= xb <= nodriza[0] + 35 and nodriza[1] - 35 <= yb <= nodriza[1] + 35:
                Explosion_sound.play()
                screen.blit(expt, (nodriza[0], nodriza[1]))
                puntaje += 1
                nodrizas.remove(nodriza)
                swBal = False

    # Generación de nuevas nodrizas y balas de nodrizas
    while len(nodrizas) < 5:
        generar_nodriza()

    for nodriza in nodrizas:
        if random.randint(0, 1000) < 5:
            crear_bala_nodriza(nodriza[0] + 20, nodriza[1] + 40)

    # Detección de colisión de las balas de nodrizas con la nave del jugador
    for bala_nodriza in balas_nodriza:
        if PosX <= bala_nodriza[0] <= PosX + 50 and PosY <= bala_nodriza[1] <= PosY + 50:
            vidas -= 1
            balas_nodriza.remove(bala_nodriza)

    # Actualización del puntaje y vidas en pantalla
    puntaje_text = font.render("Puntaje: " + str(puntaje), True, (255, 255, 255))
    vidas_text = font.render("Vidas: " + str(vidas), True, (255, 255, 255))
    screen.blit(puntaje_text, (10, 10))
    screen.blit(vidas_text, (10, 50))

    # Dibujo del botón de pausa
    pygame.draw.rect(screen, (255, 0, 0), boton_pausa)
    pygame.display.update()

    # Control de la velocidad del juego
    reloj.tick(60)

# Salida del juego
pygame.quit()
sys.exit()
