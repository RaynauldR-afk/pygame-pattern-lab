import pygame, random, math
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock(); particles=[]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    for _ in range(8):
        a=random.uniform(-math.pi*.85,-math.pi*.15); speed=random.uniform(2,7)
        particles.append([W/2,H-20,math.cos(a)*speed,math.sin(a)*speed,random.randint(35,75)])
    screen.fill((7,10,25))
    for p in particles[:]:
        p[0]+=p[2]; p[1]+=p[3]; p[3]+=.12; p[4]-=1
        if p[4]<=0: particles.remove(p); continue
        col=(255,max(50,p[4]*3),30)
        pygame.draw.circle(screen,col,(int(p[0]),int(p[1])),max(1,p[4]//15))
    pygame.display.flip(); clock.tick(60)
pygame.quit()
