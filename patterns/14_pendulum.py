import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock(); t=0
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.025; angle=.9*math.sin(t); x=450+260*math.sin(angle); y=90+260*math.cos(angle)
    screen.fill((12,15,28)); pygame.draw.line(screen,(190,200,220),(450,90),(x,y),3)
    pygame.draw.circle(screen,(255,130,70),(int(x),int(y)),24); pygame.draw.circle(screen,(230,230,245),(450,90),6)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
