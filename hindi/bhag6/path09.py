# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 6 : प्रोग्रामिङ्ग का आरम्भ : पाठ 9 : फंक्शन : अपना औजार बनाओ
# https://github.com/Sangkrit-org/balved

def namaste(naam):
    print("नमस्ते,", naam, "! ॐ सांकृतम्!")
 
namaste("अग्नि")
namaste("रश्मि")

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
