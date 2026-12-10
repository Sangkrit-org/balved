# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 6 : प्रोग्रामिङ्ग का आरम्भ : पाठ 12 : पहला सीखने वाला प्रोग्राम
# https://github.com/Sangkrit-org/balved

udaharan = [
    (150, 8, "सेब"), (170, 7, "सेब"), (140, 9, "सेब"),
    (120, 2, "नीबू"), (100, 3, "नीबू"), (110, 2, "नीबू"),
]

def doori(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
 
def pehchano(naya):
    sab_se_nikat = min(udaharan, key=lambda u: doori(u, naya))
    return sab_se_nikat[2]
 
print(pehchano((160, 8)))   # सेब
print(pehchano((105, 3)))   # नीबू
