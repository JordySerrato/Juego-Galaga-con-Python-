import pygame
from pygame.locals import *
import sys
import random

# Inicialización de Pygame
pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Galaga Peruano...!!!")
fondo = pygame.image.load("Galaxia.png")
PosX = 250
PosY = 500
velocidad = 10
nave2 = pygame.image.load("Nodriza.png")
pxnod = 20
pynod = 20
bala = pygame.image.load("bala.png")
expt = pygame.image.load("Explota.png")
pxnod = 20
pynod = 20
reloj = pygame.time.Clock()

# Carga de música y configuración de variables
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.play(-1)

yb=0
xb=0
swMov=True
swBal=False
ejecuta=True
juego_iniciado=False
pausa=False

# Configuración de fuente
font=pygame.font.SysFont(None,36)

# Clase para representar enemigos
class Enemigo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Nodriza.png")
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(50, 550)
        self.rect.y = random.randint(50, 200)
        self.velocidad = random.randint(1, 3)
    
    def update(self):
        self.rect.y += self.velocidad
        if self.rect.y > 600:
            self.rect.y = random.randint(-100, -50)
            self.rect.x = random.randint(50, 550)

enemigos = pygame.sprite.Group()
for _ in range(5):
    enemigo = Enemigo()
    enemigos.add(enemigo)

puntuacion = 0
font_puntuacion = pygame.font.SysFont(None, 24)

# Clase para representar la nave del jugador
class Nave(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("jet1.png")
        self.rect = self.image.get_rect()
        self.rect.x = 250
        self.rect.y = 500

# Clase para representar las nodrizas
class Nodriza(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Nodriza.png")
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(50, 550)
        self.rect.y = 50
        self.velocidad = random.randint(1, 3)
        self.cooldown = 0

    def update(self):
        self.rect.y += self.velocidad
        if self.rect.y > 600:
            self.rect.y = random.randint(-100, -50)
            self.rect.x = random.randint(50, 550)
        if self.cooldown > 0:
            self.cooldown -= 1

        if self.cooldown == 0:
            bala_nodriza = BalaNodriza(self.rect.x, self.rect.y)
            balas_nodriza.add(bala_nodriza)
            self.cooldown = 50

class BalaNodriza(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("bala.png")
        self.rect = self.image.get_rect()
        self.rect.center = (x + 25, y)

    def update(self):
        self.rect.y += 5
        if self.rect.y > 600:
            self.kill()

# Crear objetos sprite para la nave del jugador y las nodrizas
nave_jugador = Nave()
nodrizas = pygame.sprite.Group()
for _ in range(3):
    nodriza = Nodriza()
    nodrizas.add(nodriza)

# Crear grupo de balas de nodriza
balas_nodriza = pygame.sprite.Group()

# Contador de vidas
vidas = 3

# Bucle principal del juego
while ejecuta:
    screen.blit(fondo,(0,0))
    
    for evento in pygame.event.get():
        if evento.type == QUIT:
            ejecuta = False
        elif evento.type == MOUSEBUTTONDOWN:
            ejecuta = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == K_RETURN:
                juego_iniciado = True
            elif evento.key == K_ESCAPE:  
                pausa = not pausa  
                if pausa:
                    pygame.mixer.music.pause()  
                else:
                    pygame.mixer.music.unpause()
                    
    # Verificación de si el juego está iniciado    
    if not juego_iniciado:  
        text = font.render("Presiona Enter para comenzar", True,(255,255,255))
        screen.blit(text,(150,300))
        pygame.display.update()
        continue
    
    # Dibujar elementos en pantalla   
    screen.blit(nave_jugador.image,(nave_jugador.rect.x, nave_jugador.rect.y))
    
    # Gestión de pausa    
    if(pausa):
        text=font.render("PAUSA",True,(255,255,255))
        screen.blit(text,(250,300))
        pygame.display.update()
        continue
    
    # Captura de eventos de teclado    
    keys=pygame.key.get_pressed()  
    if keys[K_RIGHT]:
        nave_jugador.rect.x += velocidad
        if(nave_jugador.rect.x > 500):
            nave_jugador.rect.x = 20
    elif keys[K_LEFT]:
        nave_jugador.rect.x -= velocidad
        if(nave_jugador.rect.x < 20):
            nave_jugador.rect.x = 500
    elif keys[K_DOWN]:  
        nave_jugador.rect.y += velocidad
        if(nave_jugador.rect.y > 500):
            nave_jugador.rect.y = 20
    elif keys[K_UP]:
        nave_jugador.rect.y -= velocidad
        if(nave_jugador.rect.y < 20):
            nave_jugador.rect.y = 500
    elif keys[K_SPACE]:
        if not swBal:
            yb = nave_jugador.rect.y - 20
            xb = nave_jugador.rect.x + 25
            swBal = True
            
    # Movimiento del proyectil                
    if swBal:
        yb -= 6
        screen.blit(bala,(xb,yb))
        if(yb < 0):
            swBal = False
        if(20 <= yb <= 45) and (pxnod-35 <= xb <= pxnod+35):
            screen.blit(expt,(pxnod,pynod))
            ejecuta = False
            
    # Movimiento de la nave nodriza y disparo
    for nodriza in nodrizas:
        nodriza.update()

    # Colisiones entre el jugador y los enemigos
    colisiones_nave_enemigo = pygame.sprite.spritecollide(nave_jugador, enemigos, True)
    for colision in colisiones_nave_enemigo:
        puntuacion += 10
        vidas -= 1

    # Actualizar y dibujar enemigos
    enemigos.update()
    enemigos.draw(screen)

    # Actualizar y dibujar nodrizas y balas de nodrizas
    nodrizas.update()
    nodrizas.draw(screen)
    balas_nodriza.update()
    balas_nodriza.draw(screen)

    # Mostrar la puntuación y el contador de vidas
    texto_puntuacion = font_puntuacion.render(f"Puntuación: {puntuacion}", True, (255, 255, 255))
    screen.blit(texto_puntuacion, (10, 10))
    texto_vidas = font_puntuacion.render(f"Vidas: {vidas}", True, (255, 255, 255))
    screen.blit(texto_vidas, (500, 10))

    # Menú de fin de juego
    if not ejecuta:
        texto_fin = font.render("Fin del juego. Presiona Enter para jugar de nuevo o Esc para salir.", True, (255, 255, 255))
        screen.blit(texto_fin, (50, 300))
        if evento.type == pygame.KEYDOWN:
            if evento.key == K_RETURN:
                ejecuta = True
                puntuacion = 0
                vidas = 3
                enemigos.empty()
                nodrizas.empty()
                balas_nodriza.empty()
                for _ in range(5):
                    enemigo = Enemigo()
                    enemigos.add(enemigo)
                for _ in range(3):
                    nodriza = Nodriza()
                    nodrizas.add(nodriza)
            elif evento.key == K_ESCAPE:
                ejecuta = False

    pygame.display.update()
    pygame.time.Clock().tick(60)

pygame.quit()
sys.exit()
