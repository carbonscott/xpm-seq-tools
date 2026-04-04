---
title: "Vivado ILA in LCLS Development or Production"
confluence_page_id: "596688339"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=596688339"
version: 4
last_modified: "2025-05-28T12:18:20.556-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Vivado ILA in LCLS Development or Production"
---

The Integrated Logic Analyzer for Xilinx Vivado can be accessed in the
LCLS environment using the Xilinx Virtual Cable implementation.  There
are two implementations that are relevant to LCLS installations:
ethernet-based and pcie-based.  Both solutions provide an XVC interface
via rogue, which should be running at all times.  The port number for
the network connection is 2542 by default, but may be specialized
particular where there are multiple boards per host.  For the XPMs, the
port number is found as the --xvc argument in ~tmoopr/daq/neh-base.py.

## Vivado

In another window, launch vivado (on psbuild-rhel7, for instance)

> ssh psbuild-rhel7  
> source
> /afs/slac/g/reseng/xilinx/vivado_2023.1/Vivado/2023.1/settings64.sh  
> vivado &

Choose "Open Hardware Manager" to open the waveform displays, and then
within the "Open Target" dialog, choose "Auto Connect".

  

Right click on the localhost entry, add Xilinx Virtual Cable connection
to the remote host (drp-neh-ctl002, in this case).

  

Select "debug_bridge_0" and then navigate to the appropriate probes file
("xtpg-xxx.ltx", in this case).

You should now see the integrated logic analyzer display in Vivado.

  

**\*\*IMPORTANT\*\***  
After you close Vivado, a process named "hw_server" may still be
running.  This process maintains connections to the boards used in
debugging, and those connections generate additional traffic on the pcie
and private ethernet interfaces.  It's recommended to kill this process
to eliminate extra traffic that might interfere with the operation of
the DAQ.

  

  
