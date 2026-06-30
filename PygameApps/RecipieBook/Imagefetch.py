import pygame
import io
import requests
pygame.init()

width = 600
height = 400
screen = pygame.display.set_mode((width, height))
Black = (0, 0, 0)
remaining = True

imageurl = "https://www.themealdb.com/images/media/meals/04axct1763793018.jpg"


def loadimage(url):
    try:
        response = requests.get(url)
        file = io.BytesIO(response.content)
        image = pygame.image.load(file).convert()
        return image
    except:
        print("There was an error fetching.")

image = loadimage(imageurl)

if image:
    image = pygame.transform.scale(image, (width,height))
        
    
while remaining:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False

    if image:
        screen.blit(image, (0, 0))

    pygame.display.update()

