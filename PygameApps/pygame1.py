import pygame
pygame.init()
width = 1545
height = 810
screen = pygame.display.set_mode((width,height))
White = (255,255,255)
remaining = True

while remaining:
    screen.fill(White)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False
            
    pygame.draw.rect(screen,(255,0,0),(300,200,400,200))
    pygame.draw.rect(screen,(255,0,0),(50,200,200,200))
    pygame.draw.circle(screen,(128,252,155),(50,450),50)
    pygame.draw.ellipse(screen,(220,150,200),(300,400,700,600))    
    pygame.draw.polygon(screen,(0,0,255),[(1000,100),(1200,300),(800,300)])
    pygame.draw.line(screen,(0,0,0),(0,0),(1545,810),5) #thickness 5 staring coordinate is (0,0) ending coordinate is (1545,810) color is black(0,0,0)
    pygame.display.update()