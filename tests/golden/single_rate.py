from psdaq.seq.seq import *

seqcodes = {0: '10kHz'}

instrset = []
instrset.append( ControlRequest([0]) )
instrset.append( Wait( marker="910kH", occ=91 ) )
instrset.append( Branch.unconditional(0) )
