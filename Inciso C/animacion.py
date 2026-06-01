import pygame
import sys

pygame.init()
pygame.mixer.init()

ANCHO, ALTO = 900, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("La Vaca Lola Rock")
reloj = pygame.time.Clock()

try:
    vaca_cerrada = pygame.image.load("img1.jpg")  
    vaca_abierta1 = pygame.image.load("img2.jpg") 
    vaca_abierta2 = pygame.image.load("img3.jpg") 
    
    pygame.mixer.music.load("rock.mp3")       
    voz_artista = pygame.mixer.Sound("rockA.mp3") 
except pygame.error as e:
    print(f"Error al cargar los archivos: {e}")
    sys.exit()

TAMANO_VACA = (900, 600)
vaca_cerrada = pygame.transform.scale(vaca_cerrada, TAMANO_VACA)
vaca_abierta1 = pygame.transform.scale(vaca_abierta1, TAMANO_VACA)
vaca_abierta2 = pygame.transform.scale(vaca_abierta2, TAMANO_VACA)

pos_x = (ANCHO - TAMANO_VACA[0]) // 2
pos_y = (ALTO - TAMANO_VACA[1]) // 2

intervalos_canto = [
    (3, 5), # And how does 
    (9, 11),  # Lola the cow
    (12, 14), # Lola the cow
    (15, 20), # She's got a head...
    (21, 23), # Lola the cow
    (24, 27)  # Lola the cow
]

momentos_solo_img2 = [
    (5, 8),   # the cow go?
    (27, 29)  # And she goes mo6
]

pygame.mixer.music.play()
voz_artista.play()

print("Show en marcha")

ejecutando = True
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    tiempo_actual = pygame.mixer.music.get_pos() / 1000.0

    esta_cantando = any(inicio <= tiempo_actual < fin for inicio, fin in intervalos_canto)
    
    es_momento_fijo_img2 = any(inicio <= tiempo_actual < fin for inicio, fin in momentos_solo_img2)

    pantalla.fill((40, 40, 40))

    if es_momento_fijo_img2:
        pantalla.blit(vaca_abierta1, (pos_x, pos_y))
        
    elif esta_cantando:
        if int(tiempo_actual / 0.35) % 2 == 0:
            pantalla.blit(vaca_abierta1, (pos_x, pos_y))
        else:
            pantalla.blit(vaca_abierta2, (pos_x, pos_y))
            
    else:
        pantalla.blit(vaca_cerrada, (pos_x, pos_y))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()