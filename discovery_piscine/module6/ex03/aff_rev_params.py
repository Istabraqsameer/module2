#!/usr/bin/env python3
import sys
parameters =sys.argv
if len( parameters) <=2:
  print ("none")
else:
  parameters.pop(0)
  i=len(parameters)-1
  while i>=0:
     print (parameters[i])
     i-=1

