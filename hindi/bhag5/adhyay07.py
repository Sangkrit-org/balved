# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 5 : गणित, सार्वत्रिक भाषा : अध्याय 7 : तर्क से कम्प्यूटर तक
# https://github.com/Sangkrit-org/balved

def ma_sa(a, b):
    while b != 0:
        a, b = b, a % b
    return a
 
print(ma_sa(1071, 462))
