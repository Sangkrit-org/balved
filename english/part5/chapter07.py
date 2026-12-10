# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 5: Mathematics, the Universal Language : Chapter 7: From Logic to the Computer
# https://github.com/Sangkrit-org/balved

def ma_sa(a, b):
    while b != 0:
        a, b = b, a % b
    return a
 
print(ma_sa(1071, 462))
