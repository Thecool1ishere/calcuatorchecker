import pygame
import os

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

BLACK = (0, 0, 0)

songs = os.listdir("./songs")
images = os.listdir("./Images")
currentindex = 0
musicplaying = True
vol = 1.0
pygame.mixer.music.load("./songs/" + songs[currentindex])
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(vol)

def playsong():
    global musicplaying
    if musicplaying:
        pygame.mixer.music.pause()
        musicplaying = False
    else:
        pygame.mixer.music.unpause()
        musicplaying = True

def nextsong():
    global currentindex
    currentindex = (currentindex + 1) % len(songs)
    pygame.mixer.music.load("./songs/" + songs[currentindex])
    pygame.mixer.music.play(-1)

def prevsong():
    global currentindex
    currentindex = (currentindex - 1) % len(songs)
    pygame.mixer.music.load("./songs/" + songs[currentindex])
    pygame.mixer.music.play(-1)

class Button:
    def __init__(self, x, y, w, h, text, action):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.action = action

    def draw(self):
        pygame.draw.rect(screen, (120,155,200), self.rect)
        font = pygame.font.SysFont("Arial", 18)
        txt = font.render(self.text, True, (255,255,255))
        screen.blit(txt, (self.rect.x+5, self.rect.y+10))

    def click(self, pos):
        if self.rect.collidepoint(pos):
            self.action()

playbutton = Button(350, 530, 90, 40, "Play / Pause", playsong)
prevbutton = Button(310,530,30,40,"|<<", prevsong)
nextbutton = Button(450,530,30,40,">>|", nextsong)

running = True
while running:
    screen.fill(BLACK)

    if currentindex < len(images):
        cover = pygame.image.load("./Images/" + images[currentindex])
        cover = pygame.transform.scale(cover, (300, 300))
        screen.blit(cover, (250, 100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                playbutton.click(event.pos)
                prevbutton.click(event.pos)
                nextbutton.click(event.pos)
            
            if event.button == 4:  # scroll up
                vol = min(1, vol + 0.1)
                pygame.mixer.music.set_volume(vol)

            if event.button == 5:  # scroll down
                vol = max(0, vol - 0.1)
                pygame.mixer.music.set_volume(vol)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                playsong()

            if event.key == pygame.K_RIGHT:
                nextsong()

            if event.key == pygame.K_UP:
                vol = min(1, vol + 0.1)
                pygame.mixer.music.set_volume(vol)

            if event.key == pygame.K_DOWN:
                vol = max(0, vol - 0.1)
                pygame.mixer.music.set_volume(vol)

    playbutton.draw()
    prevbutton.draw()
    nextbutton.draw()
    pygame.display.update()

pygame.quit()
