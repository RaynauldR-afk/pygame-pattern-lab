import pygame, math
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock()
canvas=pygame.Surface(screen.get_size()); canvas.fill((8,8,20)); t=0; prev=None
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=0.012
    x=450+190*math.cos(t)+65*math.cos(7*t)
    y=325+150*math.sin(t)-65*math.sin(7*t)
    p=(int(x),int(y))
    if prev: pygame.draw.line(canvas,(80,220,255),prev,p,2)
    prev=p; screen.blit(canvas,(0,0)); pygame.display.flip(); clock.tick(60)
pygame.quit()
