# The code is subject to Purdue University copyright policies.
# Do not share, distribute, or post online.

import sys
import queue
import hashlib
from switch import Switch
from link import Link

class MySwitch(Switch):

    def __init__(self, addr, delta):
        Switch.__init__(self, addr)  # initialize superclass
        """add your own class fields and initialization code here"""


    def ecmp(self, packet):
        flowid = packet.srcAddr + packet.dstAddr + str(packet.srcPort) + str(packet.dstPort)
        outPort = int(hashlib.sha256(flowid.encode('utf-8')).hexdigest(), 16) % 2 + 3
        self.queues[outPort].put(packet)


    def handleRecvdPacket(self, port, packet, arrivalTime):
        """Handle the packet received on the specified port.
           arrivalTime is the timeslot in which the packet was received"""
        if self.addr == "t1":
            if packet.dstAddr == "h1":
                self.queues[1].put(packet)
            elif packet.dstAddr == "h2":
                self.queues[2].put(packet)
            else:
                self.ecmp(packet)
        elif self.addr == "t2":
            if packet.dstAddr == "h3":
                self.queues[1].put(packet)
            elif packet.dstAddr == "h4":
                self.queues[2].put(packet)
            else:
                self.ecmp(packet)
        elif self.addr == "t3":
            if packet.dstAddr == "h5":
                self.queues[1].put(packet)
            elif packet.dstAddr == "h6":
                self.queues[2].put(packet)
            else:
                self.ecmp(packet)
        elif self.addr == "t4":
            if packet.dstAddr == "h7":
                self.queues[1].put(packet)
            elif packet.dstAddr == "h8":
                self.queues[2].put(packet)
            else:
                self.ecmp(packet)

        elif self.addr == "a1" or self.addr == "a2":
            if packet.dstAddr == "h1" or packet.dstAddr == "h2":
                self.queues[1].put(packet)
            elif packet.dstAddr == "h3" or packet.dstAddr == "h4":
                self.queues[2].put(packet)
            elif packet.dstAddr == "h5" or packet.dstAddr == "h6":
                self.queues[3].put(packet)
            elif packet.dstAddr == "h7" or packet.dstAddr == "h8":
                self.queues[4].put(packet)






