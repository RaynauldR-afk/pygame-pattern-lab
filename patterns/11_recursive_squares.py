import pygame, math
pygame.init(); screen=pygame.display.set_mode((800,800)); clock=pygame.time.Clock()
def square(s,x,y,size,depth):
    if depth==0 or size<3: return
    col=(80+depth*15,100+depth*10,230)
    pygame.draw.rect(s,col,(x-size/2,y-size/2,size,size),1)
    square(s,x-size*.55,y-size*.55,size*.68,depth-1)
    square(s,x+size*.55,y-size*.55,size*.68,depth-1)
    square(s,x-size*.55,y+size*.55,size*.68,depth-1)
    square(s,x+size*.55,y+size*.55,size*.68,depth-1)
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    screen.fill((8,8,20)); square(screen,400,400,180,5)
    pygame.display.flip(); clock.tick(30)
pygame.quit()
