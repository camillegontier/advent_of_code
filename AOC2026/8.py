# -*- coding: utf-8 -*-
"""
Created on Thu Dec  1 10:18:16 2022

@author: gontier
"""

##############################################################################

file_name = "8_input.txt"
with open(file_name, 'r') as f:
    lines = f.readlines()
    
seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])-1
length = int(lines[2].split()[-1])
   
##############################################################################

password = seed
N = 1
while len(password) < start + length:
    to_add = password[(N-1):(N-1+N)]
    password = password + to_add[::-1]
    N = N + 1
    # print(len(password)/100000000000000)
    
print(password[start:(start+length)])

##############################################################################

def return_letter(idx):
    
    while idx > len(seed):
        # Identify batch and position
        N = 0
        l = len(seed)
        while l < idx:
            N = N +1
            l = l + N
        n = idx - ( l - N)
        
        idx = 2*N -n
 
    return seed[idx-1]

res = [return_letter(i) for i in range(start + 100000000000000+1,start + 100000000000000+1 + length)]
res_ = ''
for i in res:
    res_ = res_+i
print(res_)
    