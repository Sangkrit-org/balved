# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 6 : प्रोग्रामिङ्ग का आरम्भ : पाठ 8 : सूची और शब्दकोश
# https://github.com/Sangkrit-org/balved

anka = [78, 92, 65, 88, 70]
print(anka[0])        # पहला मान : 78
print(len(anka))      # कितने मान : 5
anka.append(95)        # अन्त में जोड़ो
print(max(anka), min(anka), sum(anka))

phal = ["आम", "केला", "सेब"]
for p in phal:
    print("मुझे", p, "पसन्द है")

shabd = {"जलम्": "पानी", "गृहम्": "घर", "मित्रम्": "मित्र"}
print(shabd["गृहम्"])
shabd["सङ्गणकम्"] = "कम्प्यूटर"
for s in shabd:
    print(s, "=", shabd[s])
