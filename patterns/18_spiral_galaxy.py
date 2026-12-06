import pygame, math, random
pygame.init(); screen=pygame.display.set_mode((900,650)); clock=pygame.time.Clock()
stars=[]
for i in range(1800):
    arm=i%3; r=random.random()*280; a=arm*math.tau/3+r*.025+random.gauss(0,.12)
    stars.append((r,a,random.choice([(170,190,255),(255,220,170),(220,220,255)]),random.choice([1,1,2])))
t=0; running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
    t+=.002; screen.fill((3,4,15))
    for r,a,c,size in stars:
        ang=a+t*(1-r/400); x=450+math.cos(ang)*r; y=325+math.sin(ang)*r*.65
        pygame.draw.circle(screen,c,(int(x),int(y)),size)
    pygame.draw.circle(screen,(255,245,200),(450,325),9)
    pygame.display.flip(); clock.tick(60)
pygame.quit()
