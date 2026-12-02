

import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

RED = ListedColormap(["#E0E0E0", "red"]) # you can change the color to whatever you like

class GoL:

    def __init__(self,filename):
        self.field =  np.loadtxt(filename,dtype=int)# read the file with numpy and transpose (cause of the way I created the file)
        self.new_field = np.zeros_like(self.field,dtype=int) # put zeros there - this is a second array, for the next generation
        self.N, self.M = self.field.shape # get them from the shape of what you read, they are dimensions
        self.generation = 0

    def show(self):
        plt.imshow(self.field, cmap=RED)
        plt.title(f"generation {self.generation}")
        plt.show() #or save

game = GoL("hearts.txt") #make sure you have the right path
print(game.N, game.M)   # should be 40 64 
game.show() 

def check_life(self, value, nsum):
    if value==1 and  (nsum==2 or nsum==3): 
      return 1
    elif value==0 and  nsum==3:
      return 1 
    else: 
      return 0

def evolve(self):
      
        # here you need to get the new "generation"
        # two loops over the rows `i` and columns `j` of the **interior** of the field
    for i in range (1,N-1):
      for j in range (1,M-1):
         
         


        # For every cell add up its 8 neighbours
        # write the result of check_life into new_field
        # swap the fields
        #increase "generation"

  def run(self, nsteps):
        #call evolve nsteps times