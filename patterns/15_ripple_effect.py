import pygame, math
pygame.init(); W,H=800,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.08; screen.fill((3,12,25))
    for r in range(20,350,18):
        radius=r+int(8*math.sin(t-r*.03))
        pygame.draw.circle(screen,(30,120+int(80*(1+math.sin(t-r*.02))),210),(400,300),radius,2)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
