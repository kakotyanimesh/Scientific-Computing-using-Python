#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 23:01:05 2026

@author: animeshkakoty
"""

import numpy as np
import matplotlib.pyplot as plt 

x = np.array([2, 4, 6, 8, 10])

y = x**2

print(y)

plt.plot(x, y)
plt.xlabel("x value ")
plt.ylabel("y value")
plt.title("my first graph and all")
plt.grid()
plt.show()

