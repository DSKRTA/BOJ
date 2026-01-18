#!/usr/bin/python
#
# Solution to 2015/VTHS/Kitten
#
# As the problem say, the kitten is stuck on a tree.  A tree
# can be uniquely represented using a parent[] dictionary (or array) 
# because each node has a unique parent.  We read the input to 
# build the parent dict, then traverse the parent dict until we reach 
# the root.
#
# @author Godmar Back <godmar@gmail.com
#

kitten = list(map(int, input().split()))[0]
parent = dict()

while True:
    n = list(map(int, input().split()))
    if n[0] == -1:
        break

    for child in n[1:]:
        parent[child] = n[0]

pathdown = [kitten]
while kitten in parent:
    kitten = parent[kitten]
    pathdown.append(kitten)

print(" ".join(map(str, pathdown)))
