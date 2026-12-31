#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 22:43:03 2026

@author: animeshkakoty
"""

import numpy as np


"""
 . with aranage(n) we can create array in numpy starting from o to the n-1 or total n values 
    .size without brackets can give us size = n
    - with numpy we dont have to write the damm loop anymore for basic operations
    
"""
a = np.array([0, 1, 2, 3, 4])
b = np.arange(5)

print(b.size, ", is the size of b")
print(a.size, "size of a ")

print(a, b)

c = a - b
print(c, "is the subs of b from a ")

m = a * b

print(m, "multiplication of a with b")

s = b ** 2 

print(s, ", is the square of b array")



sin_value = np.sin(a)

print(sin_value, "sin values ")

print(10 * sin_value, "multiplication of sin values and 10 ")


print(a>10)

"""
see dont need to write the loop to check on each values 
"""








"""
now let's work with matrixs as matrix is behind all of this
"""


"""
m_3x1 = (2 3 5) matrix 

m_2x2 = (1 2
         3 4)

m_3x3 = (1 2 3
         4 5 6
         7 8 9)
""" 
m_3x1 = np.array([[2], [3], [5]])

print(m_3x1)

m_2x2 = np.array([
    [1, 2],
    [3, 4]
    ])

print(m_2x2)

m_3x3 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
    ]
)
print(m_3x3)


m_4x2 = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
    ])

print(m_4x2)





"""
matrix product here 

we can use
    @ for matrix multplication or 
         
    .dot(matrix1m matrix2) for multiplcation 
    it has only two parameters 
"""

m1 = np.array([
    [1, 2],
    [4, 5]
    ])

m2 = np.array([
    [4, 5],
    [6, 7]
    ])

p1 = m1 @ m2

print("the matrix product is is ")
      
print(p1)


dot = np.dot(m1, m2)

print(dot)

three = m1 @ m2 @ m1

print(three)














