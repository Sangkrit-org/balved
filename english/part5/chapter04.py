# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 5: Mathematics, the Universal Language : Chapter 4: Matra Metres and the Staircase Puzzle
# https://github.com/Sangkrit-org/balved

# total rhythm patterns of n maatraas
def matra(n):
    pichhla, abhi = 1, 1
    for _ in range(n - 1):
        pichhla, abhi = abhi, pichhla + abhi
    return abhi
 
print(matra(13))
