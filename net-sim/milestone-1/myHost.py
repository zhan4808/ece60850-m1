# The code is subject to Purdue University copyright policies.
# Do not share, distribute, or post online.

import sys
import queue
from host import Host
from packet import Packet

class MyHost(Host):

    def __init__(self, addr):
        Host.__init__(self, addr)  # initialize superclass
        """add your own class fields and initialization code here"""


    def sendPacket(self, currTimeslot, totalPktSent):
        """Send one packet out on the link"""

        """round robin flow scheduling"""
        if len(self.rrSched) > 0:
            dst, sport, dport = self.rrSched[self.rrPointer] # scheduled flow
            self.rrPointer = (self.rrPointer + 1) % len(self.rrSched)

            """send a packet from the scheduled flow"""
            seqNum = self.sFlows[(dst,sport,dport)][1]
            packet = Packet(self.addr, dst, sport, dport, seqNum, 0, 0, 0)
            self.link.send(packet, self.addr, currTimeslot)
            self.sFlows[(dst,sport,dport)][1] = seqNum + 1

            totalPktSent[0] += 1

            """delete scheduled flow if all packets from the flow have been sent out,
               assuming no packet loss"""
            if self.sFlows[(dst,sport,dport)][0] == self.sFlows[(dst,sport,dport)][1]:
                del self.sFlows[(dst,sport,dport)]
                del self.cwnd[(dst,sport,dport)]
                del self.alpha[(dst,sport,dport)]
                del self.numPktSentInCurrWin[(dst,sport,dport)]
                self.rrSched.remove((dst,sport,dport))
                if self.rrPointer >= len(self.rrSched):
                    self.rrPointer = 0


    def handleRecvdPacket(self, packet, ackQueues):
        """Handle the packet received on the link
           and send an ack for the received packet
           by enqueuing into the right ackQueue"""
        pass


    def handleRecvdAcks(self, ackQueue):
        """Handle received ACKs"""
        pass




