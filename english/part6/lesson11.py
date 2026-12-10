# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 6: Beginning Programming : Lesson 11: Working with Data
# https://github.com/Sangkrit-org/balved

mausam = ["sunny", "sunny", "cloudy", "rainy", "sunny", "cloudy", "sunny"]
 
ginti = {}
for m in mausam:
    ginti[m] = ginti.get(m, 0) + 1
 
print(ginti)

for m in ginti:
    print(m.ljust(6), "█" * ginti[m], ginti[m])

kul = len(mausam)
for m in ginti:
    print("The probability of", m, "is about", round(ginti[m] / kul, 2))
