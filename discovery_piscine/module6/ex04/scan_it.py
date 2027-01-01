#!/usr/bin/env python3

import sys

parameters = sys.argv

if len(parameters) == 3:
    key_search = parameters[1].lower()
    string_search = parameters[2].lower()
    counter_mach = 0

    for i in string_search.split():
        if i == key_search:
            counter_mach += 1

    if counter_mach == 0:
        print("none")
    else:
        print(counter_mach)
else:
    print("none")
