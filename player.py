import pygame
import sys

pygame.init()
 
screen_width = 800
screen_hieght = 600

screen = pygame.display.set_mode((screen_width,screen_hieght))
pygame.display.set_caption('Платформер')

y_speed = 0
gravity = 0.5
jamp = -10
on_ground = True

platforms = [(0,screen_width,screen_hieght,10),
             (400,200,1,1),
             (420,100,150,10),
             (200,300,100,10),
             (000,600,800,10),
             (200,500,100,10),
             (400,400,150,10)]

player = pygame.transform.scale(pygame.image.load('capibara.png'),(70,70))
player_rect = player.get_rect()
player_rect.x = 100
player_rect.y = 100
pizza = pygame.transform.scale(pygame.image.load('capibaracust.png'),(70,70))
pizza_rect = pizza.get_rect()
pizza_rect.x = 500
pizza_rect.y = 30
win = pygame.font.SysFont('Arial', 50).render("МММ, КУСТ!!!", True, (0,255,0))
bg = pygame.transform.scale(pygame.image.load('ktc.png'), (1100,900))
running = True
finish = False

bg_width,bg_hiegth = bg.get_size()

camera = pygame.Rect(0,0,screen_width,screen_hieght)

pygame.mixer.music.load('pod.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.1)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
    if not finish:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_rect.x -= 3
        
        if keys[pygame.K_RIGHT]:
            player_rect.x += 3

        if keys[pygame.K_SPACE] and on_ground:
            y_speed = jamp

        y_speed += gravity
        player_rect.y += y_speed

        if y_speed != 0:
            on_ground =False

        camera.x = player_rect.x - screen_width//2
        camera.y = player_rect.y - screen_hieght//2

        camera.x = max(0,min(camera.x, bg_width -screen_width))
        camera.y = max(0,min(camera.x, bg_hiegth - screen_hieght))

        screen.blit(bg,(-camera.x,-camera.y))
        screen.blit(player, (player_rect.x - camera.x, player_rect.y - camera.y))
        screen.blit(pizza, (pizza_rect.x - camera.x, pizza_rect.y - camera.y))

        screen.blit(bg,(0,0))
        screen.blit(player,player_rect)
        screen.blit(pizza,pizza_rect)

        for platform in platforms:
            platform_rect = pygame.Rect(platform)
            if player_rect.colliderect(platform_rect) and y_speed > 0:
                player_rect.y = platform_rect.top - player_rect.height
                y_speed = 0
                on_ground = True

        if player_rect.colliderect(pizza_rect):
            screen.blit(win,(200,200))
            finish = True

        for platform in platforms:
            pygame.draw.rect(screen,(0,200,200),platform)

    pygame.display.flip()
    pygame.time.delay(20)
pygame.quit()
sys.exit()