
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
#Exercise 3: Create a wrapper class for around numpy array for operations on matrices. 
#N = 4
#matrix1 = MyMatrix(N)         
#matrix2 = MyMatrix(N)
#print(matrix1.inverse())*
#print(matrix1.determinant())
#print(matrix1.eigenvalues())
#print(matrix1 + matrix2)*
#print(matrix1 * matrix2)*
import numpy as np 
from numpy.linalg import inv

class MyMatrix:
  def __init__(self,N):
   self.data = np.random.randint(100,size=(N,N))
  
  def __str__(self):
    return "{}".format(self.data)
 
  def __add__(self, other):
    return self.data + other.data

  def __mul__(self, other):
    return self.data*other.data

  def inverse(self):
    return np.linalg.inv(self.data)

  def determinant(self):
    return np.linalg.det(self.data)

  def eigenvalues(self):
    return np.linalg.eigvals(self.data)


N = 4
matrix1 = MyMatrix(N)         
matrix2 = MyMatrix(N)
print(matrix1.inverse())
print(matrix1.determinant())
print(matrix1.eigenvalues())
print(matrix1 + matrix2)
print(matrix1 * matrix2)

# %%
