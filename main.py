import pygame
import valores

pygame.init()

#Variable de la ventana, window
ventana = pygame.display.set_mode((valores.ANCHO_WD,valores.ALTO_WD))

run = True
while run == True:   #! - BUCLE INICIAL -

    #todo --CIERRE del JUEGO--
    for event in pygame.event.get():
        print(event)
        if event.type == pygame.QUIT:#      <- QUIT: cerrar la ventana o F4
            run = False  #!Cerramos ventana
    
    
    #!-Draw-
    ventana.fill(valores.COLOR_BK) #!color de fondo
    #? --- Zona de dibujo ---
    pygame.draw.line(ventana,(255,255,255), [50,20],[50,200],20)
    



    #! -Actualizar pantalla-
    pygame.display.flip()


