import pygame
import json
import textwrap
import io
import requests

pygame.init()
width = 1020
height = 900
screen = pygame.display.set_mode((width, height))
Black = (0, 0, 0)
remaining = True
clock = pygame.time.Clock()
white = (255, 255, 255)
gray = (200, 200, 200)
pygame.display.set_caption("Recipe book")
font = pygame.font.SysFont("arial", 20)
bigfont = pygame.font.SysFont("arial", 30)

with open("recipes.json", "r", encoding="utf-8") as f:
    recipies = json.load(f)

currindex = 0
scroll_y = 0 

image_cache = {}

def loadimage(url):
    if url in image_cache:
        return image_cache[url]
    try:
        response = requests.get(url)
        file = io.BytesIO(response.content)
        image = pygame.image.load(file).convert()
        image = pygame.transform.scale(image, (150, 150))
        image_cache[url] = image
        return image
    except:
        return None

def draw_recipie(recipie, offset):  
    screen.fill(gray)
    
    title = bigfont.render(recipie["name"], True, Black)
    screen.blit(title, (30, 20 - offset))
    metadata = font.render(f"{recipie['category']} | {recipie['origin']}", True, Black)
    screen.blit(metadata, (30, 60 - offset))
    
    if "image" in recipie:
        img = loadimage(recipie["image"])
        if img:
            screen.blit(img, (width - 180, 20 - offset))
    
    y = 110 - offset
    raw_text = recipie["instructions"]
    steps = raw_text.replace("Step", "\nStep").replace("step", "\nstep").split("\n")
    
    for step in steps:
        if step.strip():
            wrapped_step = textwrap.wrap(step, width=110)
            for line in wrapped_step:
                showtext = font.render(line, True, Black)
                screen.blit(showtext, (30, y))
                y += 25
            y += 15

    pygame.draw.rect(screen, white, (0, height-50, width, 50))
    footer = font.render("<-Prev | ESC: Quit | Next-> | Scroll to see more", True, Black)
    screen.blit(footer, (30, height - 40))

while remaining:
    clock.tick(60)
    draw_recipie(recipies[currindex], scroll_y)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:
                scroll_y = max(0, scroll_y - 20)
            if event.button == 5:
                scroll_y += 20

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                currindex = (currindex + 1) % len(recipies)
                scroll_y = 0
            elif event.key == pygame.K_LEFT:
                currindex = (currindex - 1) % len(recipies)
                scroll_y = 0
            elif event.key == pygame.K_ESCAPE:
                remaining = False

    pygame.display.flip()