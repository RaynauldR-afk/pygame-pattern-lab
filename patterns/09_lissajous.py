import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock()
layer=pygame.Surface(screen.get_size(),pygame.SRCALPHA); t=0; last=None
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.025; x=450+300*math.sin(3*t); y=325+230*math.sin(4*t+math.pi/2); p=(int(x),int(y))
    if last: pygame.draw.line(layer,(255,110,190,170),last,p,2)
    last=p; screen.fill((10,10,25)); screen.blit(layer,(0,0)); pygame.display.flip(); clock.tick(60)
pygame.quit()
