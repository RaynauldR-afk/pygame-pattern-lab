import pygame, random
pygame.init(); screen=pygame.display.set_mode((900,600)); clock=pygame.time.Clock(); trail=[]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    pos=pygame.mouse.get_pos()
    if pygame.mouse.get_pressed()[0]:
        for _ in range(3): trail.append([pos[0]+random.randint(-8,8),pos[1]+random.randint(-8,8),random.randint(20,45)])
    screen.fill((8,10,24))
    for p in trail[:]:
        p[2]-=1
        if p[2]<=0: trail.remove(p); continue
        pygame.draw.circle(screen,(100,180,255),(p[0],p[1]),max(1,p[2]//5))
    pygame.display.flip(); clock.tick(60)
pygame.quit()
