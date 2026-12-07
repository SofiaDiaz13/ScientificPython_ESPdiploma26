import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap
import matplotlib.animation as animation    


RED=ListedColormap(["#E0E0E0", "red"]) 

class GoL:

    def __init__(self,filename):
        self.field= np.loadtxt(filename,dtype=int)
        self.new_field= np.zeros_like(self.field,dtype=int) # put zeros there - this is a second array, for the next generation
        self.N, self.M= self.field.shape # get them from the shape of what you read, they are dimensions
        self.generation= 0

    def show(self):
        plt.imshow(self.field, cmap=RED)
        plt.title(f"generation {self.generation}")
        plt.show() #or save

    def check_life(self, value, nsum):
        if value== 1 and (nsum== 2 or nsum== 3):
            return 1
        elif value== 0 and nsum== 3:
            return 1
        else:
            return 0

    def evolve(self):
        for i in range(1,self.N-1):
          for j in range(1,self.M-1):
               value= self.field[i,j]
               nsum= (self.field[i-1, j-1]+ self.field[i-1, j]+ self.field[i-1, j+1]
                      + self.field[i, j-1]+self.field[i, j+1]
                      + self.field[i+1, j-1]+ self.field[i+1, j]+ self.field[i+1, j+1])
               self.new_field[i, j]= self.check_life(value, nsum)
        self.new_field,self.field= self.field, self.new_field
        self.generation=self.generation + 1

    def run(self, nsteps):
        for i in range(nsteps):
            self.evolve()

    def save_gif(self, filename, nsteps, fps=5):
        fig,ax = plt.subplots()
        image=ax.imshow(self.field,cmap=RED) 

        def update(frame):                        # FuncAnimation calls this with frame = 0, 1, 2, ...
            if frame > 0:                         # frame 0 is the picture we already have
                self.evolve()
            image.set_data(self.field)            # replace the numbers behind the picture
            ax.set_title(f"generation {self.generation}")
            return [image]
        anim= animation.FuncAnimation(fig,update, frames=nsteps+1, interval=1000 / fps)
        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)

#display
#nshow
game = GoL("hearts.txt")
print(game.N, game.M)  
game.show() 
#run
game = GoL("hearts.txt")
game.run(30)
game.show()  
#save gif 
game = GoL("hearts.txt")
game.save_gif("hearts.gif",30)
