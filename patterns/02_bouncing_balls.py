import pygame, random, math
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
balls=[]
for _ in range(35):
    balls.append([random.randint(30,W-30),random.randint(30,H-30),random.uniform(-4,4),random.uniform(-4,4),random.randint(8,22),[random.randint(80,255) for _ in range(3)]])
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((12,15,28))
    for b in balls:
        b[0]+=b[2]; b[1]+=b[3]
        if b[0]<b[4] or b[0]>W-b[4]: b[2]*=-1
        if b[1]<b[4] or b[1]>H-b[4]: b[3]*=-1
        pygame.draw.circle(screen,b[5],(int(b[0]),int(b[1])),b[4])
    pygame.display.flip(); clock.tick(60)
pygame.quit()
