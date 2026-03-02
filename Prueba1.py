# Importación de módulos y configuración inicial
import pygame
from pygame.locals import *
import sys
import time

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
ejecuta=True
pausa=False

# Configuración de fuente
font=pygame.font.SysFont(None,36)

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
    screen.blit(nave1,(PosX,PosY))
    screen.blit(nave2,(pxnod,pynod))
    
    # Gestión de pausa    
    if(pausa):
        text=font.render("PAUSA",True,(255,255,255))
        screen.blit(text,(250,300))
        pygame.display.update()
        continue
    
    # Captura de eventos de teclado    
    keys=pygame.key.get_pressed()  
    if keys[K_RIGHT]:
        PosX=PosX+velocidad
        if(PosX>500):
            PosX=20
    elif keys[K_LEFT]:
        PosX=PosX-velocidad
        if(PosX<20):
            PosX = 500
    elif keys[K_DOWN]:  
        PosY += velocidad
        if(PosY>500):
            PosY=20
    elif keys[K_UP]:
        PosY=PosY-velocidad
        if(PosY<20):
            PosY=500
    elif keys[K_SPACE]:
        if not swBal:
            yb=PosY-20
            xb=PosX+25
            swBal=True
            
    # Movimiento del proyectil                
    if swBal:
        yb=yb-6
        screen.blit(proy,(xb,yb))
        if(yb<0):
            swBal=False
        if(20<=yb<=45)and(pxnod-35<=xb<=pxnod+35):
            screen.blit(expt,(pxnod,pynod))
            ejecuta=False
            
    # Movimiento de la nave nodriza
    if(pxnod<=480)and(swMov):
        pxnod=pxnod+3
    else:
        swMov=False
    if not swMov:
        pxnod=pxnod-3
    if(pxnod<=20):
        swMov=True

    pygame.display.update()
    pygame.time.Clock().tick(60)

pygame.quit()
sys.exit()
