#!/usr/bin/env python3
import sys 
parameters =sys.argv
if len( parameters) ==1:
  print ("none")
else:
  parameters.pop(0)
  for i in parameters:
     print (i.upper(),end= " ") 
  print ( )
