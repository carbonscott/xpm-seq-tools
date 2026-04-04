---
title: "Standalone PCIe XPM"
confluence_page_id: "349300697"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=349300697"
version: 2
last_modified: "2022-07-11T09:03:47.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Standalone PCIe XPM"
---

Hardware: Xilinx KCU1500

Firmware/Software:
<https://github.com/slaclab/l2si-xpm/releases/tag/v1.2.1>

PCIe driver:
<https://github.com/slaclab/aes-stream-drivers/tree/v5.15.1/data_dev/driver>

Rogue: <https://github.com/slaclab/rogue/releases/tag/v5.12.0>

  

Here's a screenshot of my running.  You should launch the application
like so:

./xpmGui  (--enVcMask 4)

Then, if you set the monStreamEnable variable to 1, you will see the
printout in the console shown on the left of the attachment or pasted
below.  The rows labelled 'Group' show the trigger rates being
generated.  In order to enable the trigger you need to set groupL0Enable
to 1 (it's a bit mask so setting 1 turns on bit/group 0).  That register
automatically clears (refresh with the "Read" button).  You can turn off
triggers by setting groupL0Disable to 1.  You can reset the trigger
counts with groupL0Reset set to 1.  The values below are:

'L0Ena' = \# of 185.7MHz clocks where triggers have been enabled  
'L0Inh' = \# of triggers rejected due to deadtime/inhibit  
'NumL0' = \# of triggers generated  
'rTim' = \# of seconds where triggers have been enabled.

=== Thu Jun 23 17:52:13 2022 ==

{'Lane': 0, 'txDone': 1, 'txRdy ': 0, 'rxDone': 1, 'rxRdy ': 1, 'rxErr
': 0, 'rxRcv ': 928563, 'remId ': 65664}  
{'Lane': 1, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': -6439, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 2, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': 29296, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 3, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': 28470, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 4, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': -5761, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 5, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': 14086, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 6, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': 4026, 'rxRcv ': 0, 'remId ': 0}  
{'Lane': 7, 'txDone': 1, 'txRdy ': 0, 'rxDone': 0, 'rxRdy ': 0, 'rxErr
': -19154, 'rxRcv ': 0, 'remId ': 0}  
{'Group': 0, 'L0Ena': 446437021, 'L0Inh': 0, 'NumL0': 1774029, 'rTim':
480.7783303076923}  
{'Group': 1, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 2, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 3, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 4, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 5, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 6, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'Group': 7, 'L0Ena': 0, 'L0Inh': 0, 'NumL0': 0, 'rTim': 0.0}  
{'bpClk ': 185715000, 'fbClk ': 185715000, 'recClk': 185714000,
'phyClk': 156251000}

  
  
You can change the trigger rate by setting l0RateSel {0=929kHz, 1=71kHz,
2=10kHz, 3=1kHz, 4=100Hz, 5=10Hz, 6=1Hz}.  The experiments will have
much more control over this to match the beam conditions.

I hope this helps you get started.
