# The code is subject to Purdue University copyright policies.
# Do not share, distribute, or post online.

import sys

f = open('../logs/recvd-flows.txt', 'r')
l = []
for line in f:
	tokens = line.split()
	if len(tokens) > 0:
		Id = int(tokens[0].split(',')[0])
		for i in range(len(tokens)):
			if tokens[i] == "recvtput:":
				tput = tokens[i+1]
				break
		l.append((Id,tput))
f.close()

l.sort()

out = open('tput.dat', 'w')
for e in l:
	out.write(str(e[0]) + "," + e[1] + "\n")
out.close()
