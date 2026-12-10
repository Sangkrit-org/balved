# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 6: Beginning Programming : Lesson 12: The First Program That Learns
# https://github.com/Sangkrit-org/balved

udaharan = [
    (150, 8, "apple"), (170, 7, "apple"), (140, 9, "apple"),
    (120, 2, "lemon"), (100, 3, "lemon"), (110, 2, "lemon"),
]

def doori(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
 
def pehchano(naya):
    sab_se_nikat = min(udaharan, key=lambda u: doori(u, naya))
    return sab_se_nikat[2]
 
print(pehchano((160, 8)))   # apple
print(pehchano((105, 3)))   # lemon
