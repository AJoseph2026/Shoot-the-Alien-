import pgzrun
import random
WIDTH=500
HEIGHT=400
TITLE="shoot the alien!"
message="shoot the alien"
alien=Actor("alien")
def draw ():
    screen.fill("pink")
    alien.draw()
    screen.draw.text(message,(WIDTH/2,20))
    

def on_mouse_down(pos):
   global message
   if alien.collidepoint(pos):
      movealien()
      message="You have successfully shot the alien!"
   else:
      message="try again :( )"

def movealien():
 alien.x=random.randint(0,WIDTH)
 alien.y=random.randint(0,HEIGHT)

movealien()

pgzrun.go()

