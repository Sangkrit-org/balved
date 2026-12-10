# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 6 : प्रोग्रामिङ्ग का आरम्भ : पाठ 7 : दोहराव : for और while
# https://github.com/Sangkrit-org/balved

for i in range(1, 11):
    print(7, "×", i, "=", 7 * i)

bachat = 0
din = 0
while bachat < 100:
    bachat = bachat + 7
    din = din + 1
print(din, "दिन में", bachat, "रुपये")

pankti = [1]
for n in range(6):
    print(pankti)
    pankti = [1] + [pankti[k] + pankti[k + 1] for k in range(len(pankti) - 1)] + [1]
