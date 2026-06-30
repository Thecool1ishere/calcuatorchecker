import pygame
pygame.init()

width = 1000
height = 1000
screen = pygame.display.set_mode((width,height))
White = (255,255,255)
running = True
pygame.display.set_caption("Picture addition")

image = pygame.image.load("./tanjiro-kamado-6082x5416-23027.jpg")
image = pygame.transform.smoothscale(image,(1000,1000))

while running:
    screen.fill(White)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    screen.blit(image,(0,0))
    pygame.display.update()
    
pygame.quit()

