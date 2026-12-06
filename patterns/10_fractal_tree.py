import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock()
def branch(s,x,y,length,angle,depth):
    if depth==0 or length<3: return
    x2=x+math.cos(angle)*length; y2=y-math.sin(angle)*length
    pygame.draw.line(s,(70+depth*8,180,100),(x,y),(x2,y2),max(1,depth//3))
    branch(s,x2,y2,length*.72,angle+.48,depth-1); branch(s,x2,y2,length*.72,angle-.48,depth-1)
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((8,15,25)); branch(screen,450,620,115,math.pi/2,10)
    pygame.display.flip(); clock.tick(30)
pygame.quit()
