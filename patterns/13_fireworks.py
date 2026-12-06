import pygame, random, math
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock(); sparks=[]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        if e.type==pygame.MOUSEBUTTONDOWN:
            x,y=e.pos; color=[random.randrange(80,256) for _ in range(3)]
            for _ in range(100):
                a=random.random()*math.tau; v=random.uniform(1,6)
                sparks.append([x,y,math.cos(a)*v,math.sin(a)*v,random.randint(35,75),color])
    screen.fill((5,5,18))
    for p in sparks[:]:
        p[0]+=p[2]; p[1]+=p[3]; p[2]*=.99; p[3]=p[3]*.99+.04; p[4]-=1
        if p[4]<=0: sparks.remove(p); continue
        pygame.draw.circle(screen,p[5],(int(p[0]),int(p[1])),2)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
