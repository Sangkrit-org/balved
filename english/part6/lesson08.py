# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Balved: From Alphabets to AI : Part 6: Beginning Programming : Lesson 8: Lists and Dictionaries
# https://github.com/Sangkrit-org/balved

anka = [78, 92, 65, 88, 70]
print(anka[0])        # the first value: 78
print(len(anka))      # how many values: 5
anka.append(95)        # add at the end
print(max(anka), min(anka), sum(anka))

phal = ["mango", "banana", "apple"]
for p in phal:
    print("I like", p)

shabd = {"जलम्": "water", "गृहम्": "home", "मित्रम्": "friend"}
print(shabd["गृहम्"])
shabd["सङ्गणकम्"] = "computer"
for s in shabd:
    print(s, "=", shabd[s])
