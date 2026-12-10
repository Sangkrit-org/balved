# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बालवेद : अक्षर से एआई तक : भाग 5 : गणित, सार्वत्रिक भाषा : अध्याय 4 : मात्रा-छन्द और सीढ़ी की पहेली
# https://github.com/Sangkrit-org/balved

# n मात्राओं के कुल लय-ढाँचे
def matra(n):
    pichhla, abhi = 1, 1
    for _ in range(n - 1):
        pichhla, abhi = abhi, pichhla + abhi
    return abhi
 
print(matra(13))
