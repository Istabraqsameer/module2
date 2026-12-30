#!/usr/bin/env python3

input_word = input ()
result_word =""
for  i in input_word  :
     if i.isupper():
        result_word+= i.lower()
     elif i.islower():
       result_word+= i.upper()
     else :
        result_word+= i

print (result_word)
