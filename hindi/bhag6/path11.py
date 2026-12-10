# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 6 : प्रोग्रामिङ्ग का आरम्भ : पाठ 11 : आँकड़ों के साथ काम
# https://github.com/Sangkrit-org/balved

mausam = ["धूप", "धूप", "बादल", "वर्षा", "धूप", "बादल", "धूप"]
 
ginti = {}
for m in mausam:
    ginti[m] = ginti.get(m, 0) + 1
 
print(ginti)

for m in ginti:
    print(m.ljust(6), "█" * ginti[m], ginti[m])

kul = len(mausam)
for m in ginti:
    print(m, "की प्रायिकता लगभग", round(ginti[m] / kul, 2))
