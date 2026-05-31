# use tail -n3 xxx.txt | python3 forchart.py

import ast

byvac = ast.literal_eval(input())
input()
bycomp = ast.literal_eval(input())

def prntab(dct, *args):
    for a in args:
        name, key = a.split()
        print(name + '\t' + str(dct[key]))    

print("# with 1C, by positions")
prntab(byvac, "C++ cpp", "Python py", "Java java", "1C 1c")

allkeys = ["C++ cpp", "Python py", "Java java", "C# cs", "Js js", "PHP php", "Go go", "Android android"]

print("# without 1C, by positions")
prntab(byvac, *allkeys)

print("# without 1C, by companies")
prntab(bycomp, *allkeys)
