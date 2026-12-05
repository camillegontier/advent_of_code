# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

import itertools
import numpy as np

##############################################################################

file_name = "5_input.txt"

with open(file_name, 'r') as f:
    lines = f.readlines()
    commands = lines[0].split()
    
##############################################################################

numbers = []
for subset in itertools.product(commands, repeat=3):
    # print(subset)
    number = 0
    for command in subset:
        # print(command)
        
        if command == "[bksp]":
            if np.abs(number) < 10:
                number = 0
            else:
                number = int(str(number)[:-1])
                
        elif command == "[oct]":
            number = int(oct(number)[2:])
            
        elif "->" in command:
            A = command[1]
            B = command[4]
            number = int(str(number).replace(A,B))
            
        elif "/" in command:
            A = int(command[2:-1])
            number = number//A
            
        elif "*" in command:
            A = int(command[2:-1])
            number = number*A
            
        else:
            A = command[1:-1]
            number = int(str(number) + A)
    
    if number not in numbers:
        numbers.append(number)
        
##############################################################################

print(sum(numbers))

##############################################################################

def transform(number,command):
    if command == "[bksp]":
        if np.abs(number) < 10:
            number = 0
        else:
            if int(str(number)[:-1]) < 10000:
                number = int(str(number)[:-1])
            
    elif command == "[oct]":
        if int(oct(number)[2:]) < 10000:
            number = int(oct(number)[2:])
        
    elif "->" in command:
        A = command[1]
        B = command[4]
        if int(str(number).replace(A,B)) < 10000:
            number = int(str(number).replace(A,B))
        
    elif "/" in command:
        A = int(command[2:-1])
        if number//A < 10000:
            number = number//A
        
    elif "*" in command:
        A = int(command[2:-1])
        if number*A < 10000:
            number = number*A
        
    else:
        A = command[1:-1]
        if int(str(number) + A)< 10000:
            number = int(str(number) + A)
        
    return number

##############################################################################

number = [0]
new_numbers = [0]
keepgoing = True
it = 0
while keepgoing:
    it = it+1
    print(it)
    print(len(new_numbers))
    new_new_numbers= []
    for n in new_numbers:
        for command in commands:
            if transform(n,command) not in number:
                new_new_numbers.append(transform(n,command))
    
    new_numbers   =     new_new_numbers
    if len(new_new_numbers) == 0:
        keepgoing = False
    else:
        for nn in new_new_numbers:
            if nn not in number:
                number.append(nn)
            
print(sum(number))
    
                
        
