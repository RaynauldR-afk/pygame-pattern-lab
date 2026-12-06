import pygame, math
pygame.init(); screen=pygame.display.set_mode((800,800)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((8,8,22)); t+=.02
    for i in range(12):
        a=i*math.tau/12+t; points=[]
        for j in range(7):
            r=70+j*28+25*math.sin(t*2+j+i)
            points.append((400+math.cos(a+j*.08)*r,400+math.sin(a+j*.08)*r))
        pygame.draw.lines(screen,(100+i*10,120,240),False,points,2)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
