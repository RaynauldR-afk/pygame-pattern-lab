import pygame, random
pygame.init()
W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
stars=[[random.uniform(-W/2,W/2),random.uniform(-H/2,H/2),random.uniform(1, W/2)] for _ in range(260)]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((2,3,18))
    for s in stars:
        s[2]-=5
        if s[2]<=1: s[:]=[random.uniform(-W/2,W/2),random.uniform(-H/2,H/2),W/2]
        k=220/s[2]; x=int(W/2+s[0]*k); y=int(H/2+s[1]*k)
        if 0<=x<W and 0<=y<H:
            r=max(1,int(3*(1-s[2]/(W/2))))
            pygame.draw.circle(screen,(min(255,int(255*k/3)),min(255,int(220*k/3)),255),(x,y),r)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
