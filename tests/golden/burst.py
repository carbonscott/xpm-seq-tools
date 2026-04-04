from psdaq.seq.seq import *

seqcodes = {0: 'burst_100'}

instrset = []
first = len(instrset)
#   100 bunches / _train
instrset.append(ControlRequest([0]))
iinstr=len(instrset)
instrset.append( FixedRateSync(marker="910kH", occ=1 ) )
instrset.append(ControlRequest([0]))
instrset.append(Branch.conditional(line=iinstr,counter=1,value=98))
iinstr = len(instrset)
instrset.append( FixedRateSync(marker="910kH", occ=4095) )
instrset.append( Branch.conditional(line=iinstr, counter=3, value=221) )
instrset.append( FixedRateSync(marker="910kH", occ=811 ) )
instrset.append( Branch.unconditional(first) )
