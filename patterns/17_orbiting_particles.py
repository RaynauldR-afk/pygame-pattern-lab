import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.025; screen.fill((5,8,22)); pygame.draw.circle(screen,(255,210,90),(450,325),28)
    for i in range(8):
        a=t*(1+i*.08)+i*math.tau/8; r=90+i*23
        x=450+math.cos(a)*r; y=325+math.sin(a)*r*.65
        pygame.draw.circle(screen,(100+i*18,160,255),(int(x),int(y)),7)
        pygame.draw.circle(screen,(40,65,100),(450,325),r,1)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
