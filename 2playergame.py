import pygame,time
pygame.init()
W,H=1920,1080
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Rocket Race")
space=pygame.image.load("space.png")
space=pygame.transform.scale(space,(W,H))
bg=pygame.transform.scale(pygame.image.load("bg.png"),(2300,1500))
ironman=pygame.transform.scale(pygame.image.load("ironman.png"),(200,200))
soldier=pygame.transform.scale(pygame.image.load("soldier.png"),(200,200))
ironman=pygame.transform.flip(ironman,True,False)
border=pygame.Rect(W/2-10,0,20,H)
bullet=pygame.image.load("bullet.png")
sbullet=pygame.transform.rotate(bullet,-135)
ibullet=pygame.transform.rotate(bullet,45)
sbullet=pygame.transform.scale(sbullet, (80,30))
ibullet=pygame.transform.scale(ibullet, (80,30))
def handlemovement(green,blue,keys):
    if keys[pygame.K_w] and green.y>0:
        green.y-=10
    if keys[pygame.K_s] and green.y<H-green.height:
        green.y+=10
    if keys[pygame.K_a] and green.x>0:
        green.x-=10
    if keys[pygame.K_d] and green.x<border.x-green.width:
        green.x+=10
    if keys[pygame.K_UP] and blue.y>0:
        blue.y-=10
    if keys[pygame.K_DOWN] and blue.y<H-blue.height :
        blue.y+=10
    if keys[pygame.K_LEFT]and blue.x>border.x+border.width:
        blue.x-=10
    if keys[pygame.K_RIGHT] and blue.x<W-blue.width:
        blue.x+=10





def draw(green,blue,sbullets,ibullets):
    screen.blit(space,(0,0))
    screen.blit(bg,(-100,-100))
    # pygame.draw.rect(screen,"green",green)
    # pygame.draw.rect(screen,"blue",blue)
    screen.blit(ironman,(blue.x-30,blue.y))
    screen.blit(soldier,(green.x-30,green.y))
    pygame.draw.rect(screen,"black",border)
    for i in sbullets:
        screen.blit(sbullet,(i.x,i.y))
    for i in ibullets:
        screen.blit(ibullet,(i.x,i.y))
    pygame.display.update()

def main():
    green=pygame.Rect(300,H/2,150,200)
    blue=pygame.Rect(W-400,H/2,150,200)
    sbullets=[]
    ibullets=[]
    while True:
        draw(green,blue,sbullets,ibullets)
        for e in pygame.event.get():
        # print(e)
            if e.type==pygame.QUIT:
                pygame.quit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_LSHIFT:
                    b=pygame.Rect(green.x-50+green.width,green.y+green.height//2,80,30)
                    sbullets.append(b)
                if e.key==pygame.K_RSHIFT:
                    b=pygame.Rect(blue.x-50,blue.y+blue.height//2,80,30)
                    ibullets.append(b)
                

        keys=pygame.key.get_pressed()
        handlemovement(green,blue,keys)

main()