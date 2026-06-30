import pygame
pygame.init()
width = 800
height = 600
screen = pygame.display.set_mode((width, height))
Green = (0, 255, 0)
white = (255, 255, 255)
remaining = True
font = pygame.font.Font(None, 36)
buttonrect = pygame.Rect(200, 150, 200, 60)
btntxt = font.render("Click", True, white)
while remaining:
    screen.fill(Green)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False
    pygame.draw.rect(screen, (0, 0, 0), buttonrect)
    centertxt = btntxt.get_rect(center=buttonrect.center)
    screen.blit(btntxt,centertxt)
    pygame.display.update()