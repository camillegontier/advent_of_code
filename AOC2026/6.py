# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

import itertools
import copy as copy 
import numpy as np
##############################################################################

file_name = "6_input.txt"
with open(file_name, 'r') as f:
    lines = f.readlines()
    
##############################################################################

links = {}
for line in lines:
    print(line)
    line = line[:-1]
    origin = line.split('-')[0]
    if origin not in links.keys():
        links[origin] = []
    childs = line.split('-')[1].split(',')
    for child in childs:
        if child not in links.keys():
            links[child] = []
        if child not in links[origin]:
            links[origin].append(child)
        if origin not in links[child]:
            links[child].append(origin)
            
##############################################################################

# number_steps = {}
# for idx,i in enumerate(links.keys()):
#     print(str(idx/len(links.keys())))
#     n = 0    
#     if len(links[i]) == 4:
        
#         keepgoing = True
#         checked_nodes = [i]        
#         nodes_to_check = links[i]

#         while keepgoing:
                        
#             n = n+1
            
#             new_nodes_to_check = []
#             for j in nodes_to_check:

#                 if j not in checked_nodes:
#                     checked_nodes.append(j)
#                 for jj in links[j]:
#                     if jj not in checked_nodes:
#                         if jj not in nodes_to_check:
#                             new_nodes_to_check.append(jj)
                            
#                 nodes_to_check = new_nodes_to_check
#                 # checked_nodes = []
                    
            
#             if len(nodes_to_check) < (n+2)*2+(n)*2:
                
#                 keepgoing = False
                
#     number_steps[i] = n
    
# ##############################################################################

# max_steps = 0
# max_steps_value = ''
# for i in number_steps.keys():
#     if number_steps[i] > max_steps:
#        max_steps = number_steps[i]
#        max_steps_value = i
# print(max_steps_value)

##############################################################################

# Identify corners
for k in links.keys():
    if len(links[k])==2:
        print(k)
        

   
init = '1346'
coord = {}
coord[init] = [0,0]
# Fiest choice
old_point = init
next_point = links[init][1]
coord[next_point] = [1,0]
for i in range(39):
    for j in links[next_point]:
        if (j != old_point) and len(links[j])<4:
            nex = j
    coord[nex] = [coord[next_point][0]+1,coord[next_point][1]]
    old_point = next_point
    next_point = nex
 
for c in range(1,41):
    for j in links[init]:
        if j not in coord.keys():
            nex = j
    init = nex
    coord[nex] = [0,c]
    # Fiest choice
    old_point = nex
    next_point = nex
    for i in range(40):
        for j in links[next_point]:
            if (j not in coord.keys()):
                test = copy.deepcopy(links[j])
                if next_point in test:
                    test.remove(next_point)
                if set(test) & set(coord.keys()):
                    nex = j
        coord[nex] = [coord[next_point][0]+1,coord[next_point][1]]
        old_point = next_point
        next_point = nex
    
    
##############################################################################

for k in links.keys():
    if len(links[k])==2:
        print(coord[k])
    
print(np.array(coord["1"])  - np.array([47,30]))
print(np.array(coord["2"])  - np.array([29,59]))
print(np.array(coord["3"])  - np.array([56,35]))

np.array(coord["2026"])  + np.array([20,26])    

        
       
    
    
        