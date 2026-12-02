
import math 
def quadratic(a,b,c):
 disc=b**2-(4*a*c)
 if b**2 >= 4*a*c: 
     x1=(-b-math.sqrt(disc))/(2*a)
     x2=(-b+math.sqrt(disc))/(2*a)
     return ("First solution is: ", x1)
     return ("First solution is:", x2)   
 else:
     return ('this values give an imaginary solution')

#quadratic(4,-5,6)

def recaman(N):
    n=0
    l=[0]
    while n<=(N-1):
      n=n+1    
      cond=l[n-1]-n
      if cond >0 and cond not in l:
        l.append(l[n-1] -n)     
      else:
        l.append(l[n-1]+n) 
    return l

#print(recaman(10))


def factors(val):
    return [(i, val // i) for i in range(1, int(val**0.5)+1) if val % i == 0]
#print(factors(20))
