# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 6: Beginning Programming : Lesson 9: Functions: Make Your Own Tool
# https://github.com/Sangkrit-org/balved

def namaste(naam):
    print("Namaste,", naam, "! ॐ सांकृतम्!")
 
namaste("Rohan")
namaste("Rashmi")

def kshetraphal(lambai, chaudai):
    return lambai * chaudai
 
kamra = kshetraphal(5, 4)
aangan = kshetraphal(10, 6)
print(kamra + aangan)

def matra_chhand(n):
    pichhla, abhi = 1, 1
    for _ in range(n - 1):
        pichhla, abhi = abhi, pichhla + abhi
    return abhi
 
for n in range(1, 9):
    print(n, matra_chhand(n))
