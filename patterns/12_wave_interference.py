import pygame, math
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.06; screen.fill((4,8,22))
    for y in range(0,H,5):
        for x in range(0,W,5):
            d1=math.hypot(x-260,y-300); d2=math.hypot(x-640,y-300)
            v=(math.sin(d1*.045-t)+math.sin(d2*.045-t))*0.5
            c=int((v+1)*110)
            screen.fill((c//2,c,220-c//2),(x,y,4,4))
    pygame.display.flip(); clock.tick(30)
pygame.quit()
