import pygame, random
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
flakes=[[random.randrange(W),random.randrange(H),random.uniform(1,4)] for _ in range(180)]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((12,20,38))
    for f in flakes:
        f[1]+=f[2]; f[0]+=math_sway(f[1]) if False else random.uniform(-.7,.7)
        if f[1]>H: f[:]=[random.randrange(W),-5,random.uniform(1,4)]
        pygame.draw.circle(screen,(235,245,255),(int(f[0]),int(f[1])),max(1,int(f[2])))
    pygame.display.flip(); clock.tick(60)
pygame.quit()
