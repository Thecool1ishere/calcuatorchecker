# import pygame
# import random
# pygame.init()
# width = 1200
# height = 600
# screen = pygame.display.set_mode((width,height))
# White = (255,255,255)
# pygame.display.set_caption("Shooting Game")
# remaining = True

# clock = pygame.time.Clock()
# font = pygame.font.Font(None, 36)  
# person = pygame.Rect(520, 550, 60, 40)
# personspeed = 5
# spaceshipspeed = 2
 

# enemy = []
# bullets = []
# bulletspeed = 10
# last_shot_time = 0
# shoot_cooldown = 1500  
# spaceshiptimer = 6000
# start_time = pygame.time.get_ticks() 
# while remaining:
#     screen.fill(White)
#     clock.tick(60)
#     current_time = pygame.time.get_ticks()
#     elapsed_time = (current_time - start_time) // 1000
    
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             remaining = False
        
#         if current_time - lastspaceshipspawn >= spaceshiptimer:
#                 enemy.append(pygame.Rect(random.randint(0,width-60),60,60,40))
#                 lastspaceshipspawn = current_time
        
#         if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
#             if current_time - last_shot_time >= shoot_cooldown:

#                 bullets.append(pygame.Rect(person.centerx-3,person.y,6,10))
#                 last_shot_time = current_time

#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and person.x > 0:

#         person.x -= personspeed
 
#     if keys[pygame.K_RIGHT] and person.x + person.width < width:
#         person.x += personspeed


#             currentY += spaceshipspeed
#             if currentY + 40 >= height:
  
  
#         else:
#             currentX -= spaceshipspeed
#             if currentX <= 0:
#     if alive2:
#         if :
#             currentX2 -= spaceshipspeed
#             if currentX2 <= 0:

#         else:
#             currentX2 += spaceshipspeed
#             if currentX2 + 50 >= width:



#     spaceship_rect = pygame.Rect(currentX, 0, 50, 50)
#     spaceship2_rect = pygame.Rect(currentX2, 0, 50, 50)
#     for i in bullets[:]:
#         i.y -= bulletspeed
#         if i.bottom < 0:
#             bullets.remove(i)
#             continue
#         if alive1 and i.colliderect(spaceship_rect):
#             bullets.remove(i)
#             alive1 = False
#             continue
#         if alive2 and i.colliderect(spaceship2_rect):
#             bullets.remove(i)
#             alive2 = False
#             continue




        
#         pygame.draw.rect(screen, (255, 0, 0), i)
#     if alive1:
#         pygame.draw.circle(screen, (0, 0, 0), (currentX + 25, 25), 25)
#     if alive2:
#         pygame.draw.circle(screen, (255, 0, 0), (currentX2 + 25, 25), 25)
#     pygame.draw.rect(screen, (0, 255, 0), person)

#     time_text = font.render(f"Time: {elapsed_time}s", True, (0, 0, 0))
#     screen.blit(time_text, (10, 10))
    
#     pygame.display.flip()
# pygame.quit()