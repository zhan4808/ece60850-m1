import numpy as np
import matplotlib.pyplot as plt 

# creating the dataset
f = open('tput.dat', 'r')

flows = []
tput = []

for line in f:
    tokens = line.split(',')
    flows.append(int(tokens[0]))
    tput.append(float(tokens[1]))

f.close()
  
fig = plt.figure(figsize = (10, 5))

plt.ylim(0, 101)
 
# creating the bar plot
plt.bar(flows, tput, color ='red', 
        width = 0.2)
 
plt.xlabel("Flow Ids")
plt.ylabel("Throughput [Gbps]")
plt.savefig("tput-graph", bbox_inches='tight')
#plt.show()