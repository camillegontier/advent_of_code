# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

import itertools

##############################################################################

file_name = "4_input.txt"

with open(file_name, 'r') as f:
    lines = f.readlines()
    inputs = [(entry.strip()) for entry in lines]

##############################################################################

# count = 0
# for idx,line in enumerate(inputs):
#     print(idx)
    
#     l = 0
#     works = False
#     while works == False:
#         l = l+1
#         for subset in itertools.product(["r","o","y","g","b","v",], repeat=l):
#             # print(subset)
#             works_temp = 1
#             for i in range(len(line)):
#                 if (line[i] != "?") and (line[i] != subset[i%l]):
#                     works_temp = 0
#             if works_temp == 1:
#                 works = True

#     count = count + l
    
# ##############################################################################

# print(count)

##############################################################################

inputs_2 = ''
for idx,line in enumerate(inputs):
    inputs_2 = inputs_2 + line
    
line = inputs_2
l = 0
works = False
while works == False:
    l = l+1
    n = int(len(line)/l)
    elems = [line[i::l] for i in range(l)]
    works_temp = 1
    for i in elems:
        val = {}
        for j in i:
            if j in val:
                val[j] = val[j]+1
            else:
                val[j] = 1 
        if not ( len(val.keys()) == 1 or (len(val.keys()) == 2 and "?" in val.keys())):
            works_temp = 0
    if works_temp == 1:
        works = True
        
print(l)


        