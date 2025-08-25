import pygame
import sys
pygame.init()

width,height = 800,600
window = pygame.display.set_mode((width,height))
pygame.display.set_caption('PONG')

white = (255,255,255)
black = (0,0,0)

fps = 60
clock = pygame.time.Clock()
r_width, r_height = 12,100
b_size = 20

r_left = pygame.Rect(50, height//2 - r_height//2, r_width, r_height)
r_right = pygame.Rect(width-50-r_width, height//2 - r_height//2, r_width, r_height)
ball = pygame.Rect(width//2 - b_size//2, height//2 - b_size//2, b_size, b_size)

b_speed = [5,5]
r_speed = 7
ai_speed = 3

score_left = 0
score_right = 0
font = pygame.font.SysFont("Arial", 36)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    #movement   
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and r_left.top>0:
        r_left.y -= r_speed
    if keys[pygame.K_s] and r_left.bottom<height:
        r_left.y += r_speed
    
    if ball.centery<r_right.centery and r_right.top > 0:
        r_right.y -= ai_speed
    if ball.centery>r_right.centery and r_right.bottom<height:
        r_right.y += ai_speed

    ball.x += b_speed[0]
    ball.y += b_speed[1]
#collisions
    if ball.colliderect(r_left):
        ball.left = r_left.right   
        b_speed[0] *= -1

    if ball.colliderect(r_right):
        ball.right = r_right.left
        b_speed[0] *= -1
    
    if ball.top <= 0 or ball.bottom >= height:
        b_speed[1] *= -1

    #score
    if ball.left <= 0:
        score_right+=1
        ball.center = (width//2, height//2)
        b_speed[0] = 5
        b_speed[1] = 5
    if ball.right >= width:
        score_left += 1
        ball.center = (width//2, height//2)
        b_speed[0] = -5
        b_speed[1] = 5

    window.fill(black)
    pygame.draw.rect(window, white, r_left)
    pygame.draw.rect(window,white,r_right)
    pygame.draw.ellipse(window,white,ball)
    pygame.draw.aaline(window,white,(width//2,0),(width//2,height))

    text = font.render(f"{score_left}  {score_right}",True, white)
    window.blit(text,(width//2 - text.get_width()//2,20))
    pygame.display.flip()
    clock.tick(fps)
