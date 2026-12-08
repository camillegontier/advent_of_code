# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

import numpy as np

##############################################################################

file_name = "3_input.txt"

with open(file_name, 'r') as f:
    inp = f.readlines()
N = len(inp)
res = np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if inp[i][j] == "#":
            res[i,j] = 1
            
##############################################################################

count = 0
for i in range(N):
    for j in range(N):
        if res[i,j] == 1:
            for k in range(1,min(N-i,N-j)):
                if res[i+k,j] == 1 and res[i,j+k] == 1 and res[i+k,j+k] == 1:
                    count = count + 1
                    
##############################################################################

# print(count)

##############################################################################

for i in range(N):
    for j in range(N):
        if res[i,j] == 1:
            # if i > 0 or j > 0:
                for ii in range(i+1,N):
                    for jj in range(j+1,N):
                        # if (jj-j) != (ii-i):
                            if ii+(jj-j) < N and jj-(ii-i) < N and i+(jj-j) < N and j-(ii-i) < N:
                                if ii+(jj-j) >= 0 and jj-(ii-i) >= 0 and i+(jj-j) >= 0 and j-(ii-i) >= 0:

                                    if res[ii,jj] == 1 and res[ii+(jj-j),jj-(ii-i)] == 1 and res[i+(jj-j),j-(ii-i)] == 1:
                                        # if ii+(jj-j) != i and jj-(ii-i) != j:
                                            # print(i)
                                            # print(j)
                                            # print(ii)
                                            # print(jj)
                                       
                                        
                                 
                                # if res[ii,jj] == 1 and res[ii+(jj-j),jj-(ii-i)] == 1 and res[ii+(jj-j)-(ii-i),jj-(ii-i)-(jj-j)] == 1:
            
                                            count = count + 1
                        
##############################################################################

print(count)