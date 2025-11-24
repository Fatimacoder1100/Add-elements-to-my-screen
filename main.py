import pygame

pygame.init()

window = pygame.display.set_mode((600, 600))
window.fill((255, 255, 255))

done = False

yellow = (255, 255, 0)  
red = (255, 0, 0)       
blue = (0, 0, 255)      
green = (0, 255, 0)

#rectangle
pygame.draw.rect(window, yellow, (50, 50, 150, 100))

#solid circle
pygame.draw.circle(window,red,(400,300),50)

#hollow circle
pygame.draw.circle(window,blue,(400,100),50,3)

pygame.display.update()
running = True


while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    pygame.display.flip()