import pygame
import random
import os
pygame.init()
width = 1200
height = 600
screen = pygame.display.set_mode((width,height))
White = (255,255,255)
pygame.display.set_caption("Shooting Game")
remaining = True



score = 0

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)  
person = pygame.Rect(520, 550, 60, 40)
personspeed = 5
spaceshipspeed = 2
lastspaceshipspawn = 0
enemy = []
bullets = []
bulletspeed = 10
last_shot_time = 0
shoot_cooldown = 1500  
spaceshiptimer = 3500
start_time = pygame.time.get_ticks() 
while remaining:
    screen.fill(White)
    clock.tick(60)
    current_time = pygame.time.get_ticks()
    elapsed_time = (current_time - start_time) // 1000 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            remaining = False

        #spaceship spawning
    

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if current_time - last_shot_time >= shoot_cooldown:
                    bullets.append(pygame.Rect(person.centerx-3,person.y,6,10))
                    last_shot_time = current_time
                    
    
    if current_time - lastspaceshipspawn >= spaceshiptimer:
        enemy.append(pygame.Rect(random.randint(0,width-60),-2,60,40))
        lastspaceshipspawn = current_time

    for bullet in bullets[:]:
        for spaceship in enemy[:]:
            if bullet.colliderect(spaceship):
                score += 1
                if bullet in bullets:
                    bullets.remove(bullet)
                if spaceship in enemy:
                    enemy.remove(spaceship)
                break
    for i in bullets[:]:
        i.y -= bulletspeed
        if i.bottom < 0:
            bullets.remove(i)
            
    for i in bullets[:]:
        pygame.draw.rect(screen, (255, 0, 0), i) 

    for i in enemy[:]:
        i.y += spaceshipspeed
        if i.y > height:  
            enemy.remove(i)  

    for i in enemy[:]:
        pygame.draw.rect(screen, (255, 0, 0), i)

        #person movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and person.x > 0:
        person.x -= personspeed
    if keys[pygame.K_RIGHT] and person.x < width - person.width:
        person.x += personspeed
    
    time_text = font.render(f"Time: {elapsed_time}s", True, (0, 0, 0))
    screen.blit(time_text, (10, 10))

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (150, 10))

    pygame.draw.circle(screen, (0, 0, 255), (person.centerx, person.centery), 20)

    pygame.display.update()
pygame.quit()