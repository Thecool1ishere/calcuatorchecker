import pygame
pygame.init()

width = 600
height = 400
screen = pygame.display.set_mode((width, height))
Black = (0, 0, 0)
remaining = True

pygame.mixer.init()
pygame.mixer.music.load("./Song1.mp3")
pygame.mixer.music.play(-1)
musicplaying = True
vol = 1.0

while remaining:
    screen.fill(Black)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False

        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if musicplaying:
                    pygame.mixer.music.pause()
                    musicplaying = False
                else:
                    pygame.mixer.music.unpause()
                    musicplaying = True

            elif event.key == pygame.K_DOWN:
                vol = max(0, vol - 0.1)
                pygame.mixer.music.set_volume(vol)
                print(f"Volume decreased to {vol:.1f}")

            elif event.key == pygame.K_UP:
                vol = min(1, vol + 0.1)
                pygame.mixer.music.set_volume(vol)
                print(f"Volume increased to {vol:.1f}")

        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                print("Left Click")
                if musicplaying:
                    pygame.mixer.music.pause()
                    musicplaying = False
                else:
                    pygame.mixer.music.unpause()
                    musicplaying = True
            elif event.button == 2:
                print("Middle Click")
            elif event.button == 3:
                print("Right Click")
            elif event.button == 4: 
                vol = max(0, vol + 0.1)
                pygame.mixer.music.set_volume(vol)
                print(f"Scroll Up → Volume decreased to {vol:.1f}")
            elif event.button == 5: 
                vol = min(1, vol - 0.1)
                pygame.mixer.music.set_volume(vol)
                print(f"Scroll Down → Volume increased to {vol:.1f}")

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                print("Left Released")
            elif event.button == 2:
                print("Middle Released")
            elif event.button == 3:
                print("Right Released")

        if event.type == pygame.MOUSEMOTION:
            print("Mouse Moved to", event.pos)
            print(event.rel)

        if event.type == pygame.MOUSEWHEEL:
            print("Scrolling", event.y)

    pygame.draw.circle(screen, (255, 255, 255), (680, 740), 40)
    pygame.display.update()
