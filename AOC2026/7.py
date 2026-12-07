# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

##############################################################################

file_name = "7_input.txt"
with open(file_name, 'r') as f:
    lines = f.readlines()
    
##############################################################################

# Backward path
backward = {}

def extract_nodes(line):
    if "is between" in line:
        return line.split()[3],line.split()[5]
    elif " from " in line:
        return [line.split()[-1]]
    elif " is at " in line:
        return False

nodes_to_check = []
# Initialisation
for i,line in enumerate(lines):
    if "SHOVEL" in line:
        backward[0] = [i]
        for j in extract_nodes(line):
            
            nodes_to_check.append(j)

it = 0        
while len(nodes_to_check) > 0:
    it = it + 1
    backward[it] = []
    new_nodes_to_check = []
    for node in nodes_to_check:
        print(node)
        for i,line in enumerate(lines):
            if node == line.split()[0]:
                backward[it].append(i)
                if extract_nodes(line) != False:
                    for k in extract_nodes(line):
                        if k not in new_nodes_to_check:
                            
                            new_nodes_to_check.append(k)
    nodes_to_check = new_nodes_to_check
    
##############################################################################

def extract_info(line,coord):
    
    if " is at " in line:
        coord[line.split()[0]] = [int(l) for l in line.split()[-1].split(',')] 
    elif " from " in line:
        dest = line.split()[0]
        origin = line.split()[-1]
        rel = line.split()[2].split(',')
        coord[dest] = [ coord[origin][0] + int(rel[0]) , coord[origin][1] + int(rel[1]) ]
    elif ' is between ' in line:
        dest = line.split()[0]
        x1 = line.split()[-1]
        x2 = line.split()[-3]
        coord[dest] = [int((coord[x1][0] + coord[x2][0])/2),int((coord[x1][1] + coord[x2][1])/2)]
    
# Forward path
coord = {}
for i in reversed(range(len(backward))):
    for j in backward[i]:
        line = lines[j]
        extract_info(line,coord)
        
print(coord["SHOVEL"])         

############################################################################## 

# List all variables
variables = {}
l = 0
for line in lines:
    if " is at " in line:
        if line.split()[0] + '_x' not in variables.keys():
            if line.split()[0] + '_y' not in variables.keys():
                variables[line.split()[0] + '_x'] = l
                l = l+1
                variables[line.split()[0] + '_y'] = l
                l = l+1
    elif " from " in line:
        if line.split()[0] + '_x' not in variables.keys():
            if line.split()[0] + '_y' not in variables.keys():
                variables[line.split()[0] + '_x'] = l
                l = l+1
                variables[line.split()[0] + '_y'] = l
                l = l+1
        if line.split()[-1] + '_x' not in variables.keys():
            if line.split()[-1] + '_y' not in variables.keys():
                variables[line.split()[-1] + '_x'] = l
                l = l+1
                variables[line.split()[-1] + '_y'] = l
                l = l+1
    elif ' is between ' in line:
        if line.split()[0] + '_x' not in variables.keys():
            if line.split()[0] + '_y' not in variables.keys():
                variables[line.split()[0] + '_x'] = l
                l = l+1
                variables[line.split()[0] + '_y'] = l
                l = l+1
        if line.split()[-1] + '_x' not in variables.keys():
            if line.split()[-1] + '_y' not in variables.keys():
                variables[line.split()[-1] + '_x'] = l
                l = l+1
                variables[line.split()[-1] + '_y'] = l
                l = l+1
        if line.split()[-3] + '_x' not in variables.keys():
            if line.split()[-3] + '_y' not in variables.keys():
                variables[line.split()[-3] + '_x'] = l
                l = l+1
                variables[line.split()[-3] + '_y'] = l
                l = l+1
                
a = []
b = []
for line in lines:
    
    if " is at " in line:
        x = variables[line.split()[0] + '_x']
        a_temp = [0] * len(variables.keys())
        a_temp[x] = 1
        a.append(a_temp)
        b.append(float(line.split()[-1].split(',')[0]))
        y = variables[line.split()[0] + '_y']
        a_temp = [0] * len(variables.keys())
        a_temp[y] = 1
        a.append(a_temp)
        b.append(float(line.split()[-1].split(',')[1]))  
        
        
    elif " from " in line:
        
        a_temp = [0] * len(variables.keys())
        a_temp[variables[line.split()[0] + '_x']] = -1
        a_temp[variables[line.split()[-1] + '_x']] = 1
        a.append(a_temp)
        b.append(-float(line.split()[2].split(',')[0]))
        
        a_temp = [0] * len(variables.keys())
        a_temp[variables[line.split()[0] + '_y']] = -1
        a_temp[variables[line.split()[-1] + '_y']] = 1
        a.append(a_temp)
        b.append(-float(line.split()[2].split(',')[1]))
        
    elif ' is between ' in line:
        
        a_temp = [0] * len(variables.keys())
        a_temp[variables[line.split()[0] + '_x']] = 1
        a_temp[variables[line.split()[-1] + '_x']] = -0.5
        a_temp[variables[line.split()[-3] + '_x']] = -0.5
        a.append(a_temp)
        
        
        b.append(0)
        
        
        a_temp = [0] * len(variables.keys())
        a_temp[variables[line.split()[0] + '_y']] = 1
        a_temp[variables[line.split()[-1] + '_y']] = -0.5
        a_temp[variables[line.split()[-3] + '_y']] = -0.5

        a.append(a_temp)
        
        
        b.append(0)  
        
import numpy as np
x = np.linalg.lstsq(a, b)[0]
x[variables["X_x"]]
x[variables["X_y"]]
        
        