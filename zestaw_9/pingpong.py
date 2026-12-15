import pygame
import sys

# INITIALIZE THE GAME
pygame.init()   # inicjalizacja pygame, to zawsze na starcie
size = (width, height) = (700, 500)   # rozmiary okna w pikselach
screen = pygame.display.set_mode(size)   # stworzenie display Surface
pygame.display.set_caption('Ping pong')   # napis w pasku tytułu

slider_1 = pygame.Rect(0,  height//2, 10, 40)
slider_2= pygame.Rect(width-10,  height//2, 10, 40)

pileczka = pygame.Rect(width//2, height//2, 10, 10)
pileczka_x = width // 2
pileczka_y = height // 2

predkosc = 5
predkosc_2 = predkosc + 2
odbita = True

punkty_1=0 #punktacja dla obu zawodnikow
punkty_2=0
font = pygame.font.Font(None, 36)
font_duzy = pygame.font.Font(None, 72)   # duża czcionka dla napisu o wygranej
napis_wygranej = ""   # pusty napis = nikt jeszcze nie wygrał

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
        if event.type == pygame.KEYDOWN:   # naciśnięcie klawisza
            if event.key == pygame.K_RETURN and odbita == False:   # ENTER wznawia grę
                if napis_wygranej != "":   #zerujemy punkty po wygranej
                    punkty_1 = 0
                    punkty_2 = 0
                    napis_wygranej = ""
                odbita = True
    # DRAWING

    # Rysowanie różnych obiektów, sprawdzanie przekrywania, itp.
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        slider_2.top -= 10

    if keys[pygame.K_DOWN]:
        slider_2.top += 10

    if keys[pygame.K_w]:
        slider_1.top -= 10
    
    if keys[pygame.K_s]:
        slider_1.top += 10


    if odbita == True:

        pileczka_x += predkosc   # ruch piłeczki
        pileczka_y += predkosc_2
        pileczka = pygame.Rect(pileczka_x - 5, pileczka_y - 5, 10, 10)

        if pileczka_x >= width - 5:
            if pileczka.colliderect(slider_2):
                predkosc = -predkosc
            else:
                odbita = False
                punkty_1+=1
                pileczka_x = width // 2   #piłeczka wraca na środek
                pileczka_y = height // 2

        if pileczka_y >= height:
            predkosc_2 = -predkosc_2

        if pileczka_y <= 0:
            predkosc_2 = -predkosc_2

        if pileczka_x <= 5:
            if pileczka.colliderect(slider_1):
                predkosc = -predkosc
            else:
                odbita = False
                punkty_2+=1
                pileczka_x = width // 2   #piłeczka wraca na środek
                pileczka_y = height // 2

    if punkty_1 == 11:   #czy ktoś wygrał
        napis_wygranej = "Gracz 1 wygrywa"
    elif punkty_2 == 11:
        napis_wygranej = "Gracz 2 wygrywa"
    
    pygame.draw.rect(screen, (255, 255, 255), slider_1)
    pygame.draw.rect(screen, (255, 255, 255), slider_2)
    pygame.draw.circle(screen, (255, 255, 255), (pileczka_x, pileczka_y), 5)

    tekst_1 = font.render(f"{punkty_1}", True, (255, 255, 255))
    tekst_2 = font.render(f"{punkty_2}", True, (255, 255, 255))

    screen.blit(tekst_1, (10, 10))   # lewy górny róg

    tekst_2_rect = tekst_2.get_rect(topright=(width - 10, 10))   # prawy górny róg
    screen.blit(tekst_2, tekst_2_rect)

    if napis_wygranej != "":   # zielony napis na środku
        tekst_wygrana = font_duzy.render(napis_wygranej, True, (0, 255, 0))
        screen.blit(tekst_wygrana, tekst_wygrana.get_rect(center=(width // 2, height // 2 - 40)))

    pygame.display.flip() 

    clock.tick(60)
pygame.quit()   # deaktywacja pygame