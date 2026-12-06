import pygame, random
pygame.init(); W,H=900,600; screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
drops=[[random.randrange(W),random.randrange(H),random.randint(12,25),random.randint(8,16)] for _ in range(220)]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((8,13,25))
    for d in drops:
        d[1]+=d[3]; d[0]-=2
        if d[1]>H: d[:]=[random.randrange(W),-20,random.randint(12,25),random.randint(8,16)]
        pygame.draw.line(screen,(90,155,210),(d[0],d[1]),(d[0]-5,d[1]+d[2]),2)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
