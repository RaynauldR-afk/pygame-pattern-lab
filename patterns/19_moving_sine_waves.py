import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,600)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.04; screen.fill((7,12,28))
    for k in range(7):
        pts=[]
        for x in range(0,901,5):
            y=300+math.sin(x*.012+t+k*.5)*(35+k*7)+math.sin(x*.025-t)*18
            pts.append((x,int(y)))
        pygame.draw.lines(screen,(50+k*25,130,230),False,pts,2)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
