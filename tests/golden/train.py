from psdaq.seq.seq import *

seqcodes = {0: 'train_50x10'}

instrset = []
first = len(instrset)
# loop A: 10 _trains
startreq = len(instrset)
#   50 bunches / _train
instrset.append(ControlRequest([0]))
iinstr=len(instrset)
instrset.append( FixedRateSync(marker="910kH", occ=10 ) )
instrset.append(ControlRequest([0]))
instrset.append(Branch.conditional(line=iinstr,counter=1,value=48))
iinstr = len(instrset)
instrset.append( FixedRateSync(marker="910kH", occ=4095) )
instrset.append( Branch.conditional(line=iinstr, counter=3, value=21) )
instrset.append( FixedRateSync(marker="910kH", occ=420 ) )
instrset.append( Branch.conditional(startreq, 0, 9) )
# end loop A
last = len(instrset)
instrset.append( FixedRateSync(marker="1H",occ=1) )
instrset.append( Branch.unconditional(last) )
