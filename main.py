import pygame
import valores
import random

pygame.init()

#Variable de la ventana, window
ventana = pygame.display.set_mode((valores.ANCHO_WD,valores.ALTO_WD))

#control FPS
clock = pygame.time.Clock()

run = True
#Inicio
while run == True:   #! - BUCLE INICIAL -
    #todo --CIERRE del JUEGO--
    for event in pygame.event.get():
        print(event)
        if event.type == pygame.QUIT:#      <- QUIT: cerrar la ventana o F4
            run = False  #!Cerramos ventana
    
    #! -Draw-
    ventana.fill(valores.COLOR_BK) #!color de fondo
    #? --- Zona de dibujo ---
    #for i in range(0,1000,70): #(inicio,final,pasos)
    cuadrado = pygame.draw.rect(ventana,(255,255,255),(valores.CORD_X,valores.CORD_Y,50,50))
    cuadrado_azar = pygame.draw.rect(ventana,(255,255,255),(valores.AZAR_X,valores.AZAR_Y,50,50))
    
    

    #! -Fps + mov-
    clock.tick(60) #todo -control fps-

#rebote de pantalla
    if (valores.CORD_X > valores.ANCHO_WD or valores.CORD_X < 0):
        valores.VEL_X *= -1
    if (valores.CORD_Y > valores.ALTO_WD or valores.CORD_Y < 0):
        valores.VEL_Y *= -1

    valores.CORD_X += valores.VEL_X
    valores.CORD_Y += valores.VEL_Y
#---------------------------------------------------------------------
#RANDOM
    if (valores.AZAR_X > valores.ANCHO_WD or valores.AZAR_X < 0):
        valores.ANC_AZAR *= -1
    if (valores.AZAR_Y > valores.ALTO_WD or valores.AZAR_Y < 0):
        valores.ALT_AZAR *= -1

    valores.AZAR_X += valores.ANC_AZAR
    valores.AZAR_Y += valores.ALT_AZAR
#---------------------------------------------------------------------
    #! -Actualizar pantalla-
    pygame.display.flip()


