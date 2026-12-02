# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

##############################################################################

file_name = "2_input.txt"

with open(file_name, 'r') as f:
    inp = f.readlines()[0]
    
##############################################################################

dic = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
dist = 0
curr_pos = 'r'
for idx, i in enumerate(inp):
    if (dic[i] - dic[curr_pos]) > 0:
        dist = dist + (dic[i] - dic[curr_pos])
    else:
        dist = dist + (dic[i] - dic[curr_pos]) + 6
    curr_pos = i
    
###############################################################################

print(dist)

##############################################################################

val = {}

for idx, i in enumerate(inp):
    if i in val:
        val[i] = val[i]+1
    else:
        val[i] = 1 
for k in dic.keys():
    if k not in val:
        val[k] = 0

dist = 0
curr_pos = 'r'
avaib = True

while avaib:
    elem = ''
    max_dist = 0
    for j in dic.keys():
        if val[j] > 0:
        
            if (dic[j] - dic[curr_pos]) > 0:
                d = (dic[j] - dic[curr_pos])
            else:
                d = (dic[j] - dic[curr_pos]) + 6
                
            if d > max_dist:
                max_dist = d
                elem = j
                
    if elem == '':
        avaib = False
    else:            
        dist = dist + max_dist
        val[elem] = val[elem] - 1
        curr_pos = elem
    
###############################################################################

print(dist)        
        
