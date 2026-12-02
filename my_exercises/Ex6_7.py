
#Lecture 6 and 7 Exercises
 
#Exercise 1: Create a module "Exercises". Let this module have 9 functions called "ex1, ex2.., ex9". 
# Put all your exercises of Day 1 into those functions. Then in a main script run them all.

import modex

print(modex.ex1())
print(modex.ex2())
print(modex.ex3())
#%%
#Exercise 2: Create your own class for complex numbers. 
# Make sure all the arithmetic operations work and that you can print it.

#Numero complejo: a+bi

#insertar valores a,b siendo i imaginario 
#almacenar a y b, despues hacer casos para las operaciones posibles con numeros complejos

class complexx:
    def __init__(self,a,b):
        self.a=a
        self.b=b # imaginary number

    def __add__(self, other):
        a=self.a+other.a
        b=self.b+other.b
        return complexx(a,b)
    def __sub__(self, other):
        a=self.a-other.a
        b=self.b-other.b
        return complexx(a,b)
  
    def __mul__(self, other):
        a=(self.a*other.a) - (self.b*other.b)
        b=(self.b*other.a)+(other.b*self.a)
        return complexx(a,b)
    
    def __truediv__(self,other):
        den=other.a**2+other.b**2
        if den==0:
          print('the denominator is 0 insert other values')
        else:
          a=(self.a*other.a+self.b*other.b)/den
          b=(self.b*other.a-self.a*other.b)/den
          return complexx(a,b)

    def __str__(self):
        return "{0}+{1}i".format(self.a, self.b)

   
# %%
