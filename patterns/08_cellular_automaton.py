import pygame, random
pygame.init(); cell=8; cols,rows=100,70; W,H=cols*cell,rows*cell
screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock()
grid=[[random.choice([0,0,0,1]) for _ in range(cols)] for _ in range(rows)]
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        if e.type==pygame.KEYDOWN and e.key==pygame.K_SPACE: grid=[[random.choice([0,0,1]) for _ in range(cols)] for _ in range(rows)]
    nxt=[[0]*cols for _ in range(rows)]
    for y in range(rows):
        for x in range(cols):
            n=sum(grid[(y+dy)%rows][(x+dx)%cols] for dy in (-1,0,1) for dx in (-1,0,1) if dx or dy)
            nxt[y][x]=1 if n==3 or (grid[y][x] and n==2) else 0
            if nxt[y][x]: pygame.draw.rect(screen,(90,230,160),(x*cell,y*cell,cell-1,cell-1))
            else: pygame.draw.rect(screen,(8,12,20),(x*cell,y*cell,cell-1,cell-1))
    grid=nxt; pygame.display.flip(); clock.tick(12)
pygame.quit()
