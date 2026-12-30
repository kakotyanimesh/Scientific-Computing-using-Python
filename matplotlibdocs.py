#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 23:13:52 2026

@author: animeshkakoty
"""

import matplotlib.pyplot as plt 
import numpy as np

"""
plt.plot plots the graph 

=> if only one value thens it will add to y values 
=> if both added inside the plt.plot(): the first value is x axis and second one is y axis 
=> with plt.show() we are differentiating the grpahs two three graphs 
=> without show() : all graphs in one one file 

=> with 'ro' inside the plt.plot() we are pointing the points only but without it we have the whole line check the graph

=> 
"""

plt.plot([10, 12, 13, 14], [1, 2, 3, 4])
plt.title("some numbers in y axis")
# plt.show()

plt.plot([10, 12, 13, 14], [1, 2, 3, 4], 'ro')
plt.title("both x and y axis numbers here ")

plt.show()
# new graph from here 

"""
=> numpy as arange() that creates array 
    first is starting point 
    second is ending 
    last is how much we have to add a2-a1 = last 
"""
x = np.arange(0, 5, 0.2)
print(x)

"""
=> we can use 
    'ro' red circles
    'b--' as blue dashes 
    'g^' its a green fucking triangle
    
"""
plt.plot(x, x**2, 'ro', x, x, 'b--', x , np.sin(x), 'g^')


plt.show()

data = {'a': np.arange(50),
        'c': np.random.randint(0, 50, 50),
        'd': np.random.randn(50)}
data['b'] = data['a'] + 10 * np.random.randn(50)
data['d'] = np.abs(data['d']) * 100

plt.scatter('a', 'b', c='c', s='d', data=data)
plt.xlabel('entry a')
plt.ylabel('entry b')
plt.show()

















