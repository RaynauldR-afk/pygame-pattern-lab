import pygame, math
pygame.init(); W,H=480,320; screen=pygame.display.set_mode((W*2,H*2)); clock=pygame.time.Clock()
surf=pygame.Surface((W,H)); t=0; running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=0.045
    for y in range(0,H,4):
        for x in range(0,W,4):
            v=math.sin(x*.035+t)+math.sin(y*.045+t)+math.sin((x+y)*.025-t)
            c=int((v+3)*42)
            pygame.draw.rect(surf,(c, int(120+80*math.sin(v+t)),255-c),(x,y,4,4))
    pygame.transform.scale(surf,(W*2,H*2),screen); pygame.display.flip(); clock.tick(30)
pygame.quit()
