# The code is subject to Purdue University copyright policies.
# Do not share, distribute, or post online.

#!/bin/bash

cd plot

if [ -f tput.dat ]; then
	rm tput.dat
fi
if [ -f tput-graph.png ]; then
	rm tput-graph.png
fi

echo python3 parser.py
python3 parser.py

echo python3 plot.py
python3 plot.py