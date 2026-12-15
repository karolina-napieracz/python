import pygame
import sys

# INITIALIZE THE GAME
pygame.init()   # inicjalizacja pygame, to zawsze na starcie
size = (width, height) = (700, 500)   # rozmiary okna w pikselach
screen = pygame.display.set_mode(size)   # stworzenie display Surface
pygame.display.set_caption('Ping pong')   # napis w pasku tytułu

slider_1 = pygame.Rect(0,  height//2, 10, 40)
slider_2= pygame.Rect(width-10,  height//2, 10, 40)
clock = pygame.time.Clock()
# MAIN GAME LOOP
running = True   # flaga do wykrycia zakończenia while
while running:
    screen.fill((0, 0, 0))
    # HANDLE EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:   # QUIT Event
            running = False   # chcemy zakończyć pętlę while;
            # samo 'break' nie wystarczy, bo mamy zagnieżdżoną pętlę
    # DRAWING
    # Rysowanie różnych obiektów, sprawdzanie przekrywania, itp.
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        slider_1.top -= 10

    if keys[pygame.K_DOWN]:
        slider_1.top += 10

    if keys[pygame.K_w]:
        slider_2.top -= 10
        slider_2.top -= 10
    
    if keys[pygame.K_s]:
        slider_2.top += 10
    pygame.draw.rect(screen, (255, 255, 255), slider_1)
    pygame.draw.rect(screen, (255, 255, 255), slider_2)
    pileczka = pygame.draw.circle(screen,(255, 255, 255),(width/2,height/2),5)

    pygame.display.flip() 
    clock.tick(60)
pygame.quit()   # deaktywacja pygame