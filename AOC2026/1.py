# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

##############################################################################

file_name = "1_input.txt"

with open(file_name, 'r') as f:
    lines = f.readlines()
    inputs = [int(entry.strip()) for entry in lines]
    
##############################################################################

val = {}

for i in inputs:
    if i in val:
        val[i] = val[i]+1
    else:
        val[i] = 1 
        
res = [k for k, v in sorted(val.items(), key=lambda item: item[1])]

###############################################################################

print(res[-1] * res[-2] * res[-3])
print(res[0] * res[1] * res[2])

