---
title: "SC PCAV Notes"
confluence_page_id: "392831170"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=392831170"
version: 7
last_modified: "2024-11-18T06:54:16.813-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > SC PCAV Notes"
---

# 

# JESD setup

<span style="color: rgb(29,28,29);">Currently need to load a yaml config
file from the NC area.  Hope to copy and prune to SC version.</span>

<span style="color: rgb(29,28,29);">cpswLoadConfigFile("config/config_test.yaml",
"mmio", "",  "MyRoot0")</span>

# Trigger setup  

<table class="wrapped relative-table" style="width: 87.0893%;">
<colgroup>
<col style="width: 3%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 6%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 0%" />
</colgroup>
<tbody>
<tr>
<td><p>Chan</p></td>
<td><p>NC Logic</p></td>
<td><p>NC Delay</p></td>
<td><p>SC Logic</p></td>
<td><p>SC Delay</p></td>
<td><p>Function</p></td>
<td><p>Comment</p></td>
</tr>
<tr>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>00</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>45</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p><br />
</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>1H</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p><br />
</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>DSP core STDBY (Not used
for the STDBY)</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>unused</p></td>
</tr>
<tr>
<td><p>01</p></td>
<td><p>137</p></td>
<td><p><br />
</p></td>
<td><p>1MH x Dest4</p></td>
<td><p>prompt (&lt;1us)</p></td>
<td><p>DSP core ACCEL (ACCEL expect beam), latches the data from the DSP
core</p></td>
<td><p><br />
</p></td>
</tr>
<tr>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>02</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>45</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p><br />
</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>1H</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>when results are
ready</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>DiagnBus STDBY</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>unused</p></td>
</tr>
<tr>
<td><p>03</p></td>
<td><p>1</p></td>
<td><p><br />
</p></td>
<td><p>1MH</p></td>
<td><p>when results are ready</p></td>
<td><p>DiagnBus ACCEL, pushes to the BLD and BSA</p></td>
<td><p><br />
</p></td>
</tr>
<tr>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>04</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>45</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p><br />
</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>10H</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p><br />
</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>DaqMux STDBY</p></td>
<td class="highlight-#c1c7d0" data-highlight-colour="#c1c7d0"
title="Background color : Medium grey 45%"><p>unused</p></td>
</tr>
<tr>
<td><p>05</p></td>
<td><p>45</p></td>
<td><p><br />
</p></td>
<td><p>10H w/Beam</p></td>
<td><p><br />
</p></td>
<td><p>DaqMux ACCEL</p></td>
<td><p><br />
</p></td>
</tr>
</tbody>
</table>

Note that the "msgdelay" register in the timing core should be adjusted
so that the prompt trigger (ch01) can be delivered as late as possible. 
The delay difference between ch03 and ch01 determines the maximum rate
that the sysgen algorithm will produce results. 

> The set of PVs necessary to set this up are
>
> \#  Get timing from the backplane  
> caput SIOC:UNDS:PT11:0:TCRB1:OUTPUTCONFIG 2  
> \#  Setup full rate trigger for App FW  
> caput TPR:UNDS:PT11:0:CH01_RATEMODE 0  
> caput TPR:UNDS:PT11:0:CH01_FIXEDRATE 6  
> caput TPR:UNDS:PT11:0:CH01_DESTMODE 0  
> caput TPR:UNDS:PT11:0:CH01_DESTMASK 16  
> caput TPR:UNDS:PT11:0:CH01_SYS0_TCTL 0  
> caput TPR:UNDS:PT11:0:CH01_SYS2_TCTL 1  
> caput TPR:UNDS:PT11:0:TRG01_SOURCE 1  
> caput TPR:UNDS:PT11:0:TRG01_SYS2_TDES 0  
> caput TPR:UNDS:PT11:0:TRG01_SYS0_TCTL 0  
> caput TPR:UNDS:PT11:0:TRG01_SYS2_TCTL 1  
> \#  Setup full rate trigger for Diagn Bus (start this before? TRG01)  
> caput TPR:UNDS:PT11:0:TRG03_SOURCE 1  
> caput TPR:UNDS:PT11:0:TRG03_SYS2_TDES 0  
> caput TPR:UNDS:PT11:0:TRG03_SYS0_TCTL 0  
> caput TPR:UNDS:PT11:0:TRG03_SYS2_TCTL 1  
> \#  Setup 10Hz for DaqMux  
> caput TPR:UNDS:PT11:0:CH05_SYS0_TCTL 0  
> caput TPR:UNDS:PT11:0:CH05_SYS2_TCTL 1  
> caput TPR:UNDS:PT11:0:CH05_RATEMODE 2  
> caput TPR:UNDS:PT11:0:CH05_SEQNUM 1  
> caput TPR:UNDS:PT11:0:CH05_SEQBIT 13  
> caput TPR:UNDS:PT11:0:CH05_DESTMODE 0  
> caput TPR:UNDS:PT11:0:CH05_DESTMASK 16  
> caput TPR:UNDS:PT11:0:TRG05_SOURCE 5  
> caput TPR:UNDS:PT11:0:TRG05_SYS2_TDES 10000  
> caput TPR:UNDS:PT11:0:TRG05_SYS0_TCTL 0  
> caput TPR:UNDS:PT11:0:TRG05_SYS2_TCTL 1  
>   

# BSTREAM control

The "BSTREAM" is the debug stream used to view a subsample of events for
PV statistics accumulation.

Can’t find a PV for it.  cpswTreeGui gives access to the registers.  Can
set to 1MHz x Dest with 119 Hz rate limit, which gives 120 Hz max. 
Cool.

ChannelMask needs to be 0xFFFF to be consistent with pcavAsyn software.

> \#  Setup the bstream (Full Rate to SXR, rate limited to 238 Hz)  
> ./reg_tst -a 10.0.1.103 -r 0x8700040,0x20006  
> ./reg_tst -a 10.0.1.103 -r 0x87000044,0x80000017

# BLD control

### Enable:

\[weaver@lcls-dev3 srcDisplay\]\$ caput SIOC:B084:PT11:BLD1_ACQ 1

### Address/Port

\[weaver@lcls-dev3 srcDisplay\]\$ caput SIOC:B084:PT11:BLD1_MULT_ADDR
239.255.26.1

\[weaver@lcls-dev3 srcDisplay\]\$ caput SIOC:B084:PT11:BLD1_MULT_PORT
10148

### Triggering

Depend upon setting of SIOC:B084:PT11:BLD_LOCAL to NOT_GLOBAL to use the
following registers:

SIOC:B084:PT11:BLD1_DESTMODE  
:BLD1_RATEMODE  
<span style="letter-spacing: 0.0px;">:BLD1_FIXEDRATE  
</span>:BLD1_EXPSEQ  
:BLD1_FIXEDRATE  
:BLD1_ACRATE  
:BLD1_TSLOTMASK  
:BLD1_EXPSEQBIT  
:BLD1_DESTMODE  
:BLD1_DESTMASK  
:BLD1_RATELIMIT

### Channel mask and severity:

caget SIOC:B084:PT11:SIGNAL08BLDCHNMASK  
SIOC:B084:PT11:SIGNAL08BLDCHNMASK Enable

caget SIOC:B084:PT11:SIGNAL08BLDCHNSEVR

  

### Payload (reflects channel mask above)

pvinfo SIOC:B084:PT11:BLD_PAYLOAD  
SIOC:B084:PT11:BLD_PAYLOAD  
Server: 134.79.217.38:5075  
Type:  
    epics:nt/NTScalar:1.0  
        structure BldPayload  
            float CAV0TIME  
            float CAV1TIME  
            float CAV0CHARGE  
            float CAV1CHARGE

# Launching EDM

cd /usr/local/lcls/epics/iocTop/pcav/pcav-git/edm

edm -eolc -x -m "DEVICE=SIOC:B084:PT11:0" main_unds.edl

# Debugging

cpswTreeGui can be run simultaneously with a 000TopLevel.yaml which uses
port 8192.

It's like the current firmware mistakenly puts data on the diagnostic
bus from old results, since the DSP code cannot be triggered at 1MH to
produce results.  Another firmware version has been created to allow the
DSP code to produce results "late" and at a reduced rate.

# Issues

- JESD initialization is still needed after IOC boot
- Timing crossbar is not updated after IOC boot, even though the PVs
  appear to have the correct values
- Trigger registers are not updated after IOC boot, even though the PVs
  appear to have the correct values
- BLD eventSel rate is zero in 0x20000100 firmware version (BSSS and
  Bstream both work)

  
