# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

import numpy as np

##############################################################################

file_name = "9_input.txt"
with open(file_name, 'r') as f:
    lines = f.readlines()
    
N = len(lines)+2
M = len(lines[0])+2
matrix = [ [ 0 for i in range(M) ] for j in range(N) ]    
   
for i in range(N):
    for j in range(M):
        matrix[i][j] = '#'
        
for i in range(len(lines)):
    for j in range(len(lines[0])):
        matrix[i+1][j+1] = lines[i][j]

##############################################################################
