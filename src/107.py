#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 107transfer
## File description:
## 107transfer
##

import math
import sys    

def func(num, den):
    nums = []
    dens = []
    for i in range(len(num)):
        if (num[i].isnumeric()):
            nums.append(int(num[i]))
    for i in range(len(den)):
        if (den[i].isnumeric()):
            dens.append(int(den[i]))
    i = 0
    while i < 1.001:
        res_num = 0
        res_den = 0
        for j in range(len(nums)):
            res_num += nums[j] * i ** j
        for j in range(len(dens)):
            res_den += dens[j] * i ** j
        res = res_num / res_den
        print("%.3f" % i + " -> %.5f" %res)
        i += 0.001

def verification(a):
    if a == '1' or a == '2' or a == '3' or a == '4' or a == '5' or a == '6' or a == '7' or a == '8' or a == '9' or a == '0' or a == '*': 
        return 0
    else:
        return 1

def verif(argv):
    a = 0
    for i in range(len(argv)):
        if verification(argv[i]) == 1:
            print("Wrong argument")
            exit(84)
    for z in range(len(argv)):
        if argv[z] == '*':
            a += 1
    if len(argv) != a + a + 1:

        print("number missing")
        exit(84)

def main(argv):
    if len(argv) < 2:
        print("Wrong number of arguments")
        exit(84)
    verif(argv[1])
    verif(argv[2])
    func(argv[1], argv[2])
    return 0

if (__name__ == "__main__"):
    main(sys.argv)