---
title: "UED DAQ Setup"
confluence_page_id: "299932304"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=299932304"
version: 1
last_modified: "2020-12-05T18:07:19.000-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > UED DAQ Setup"
---

## Loading datadev driver at boottime

The datadev driver is built with the kernel source.  The load parameters
are set in the /etc/modprobe.d/datadev.conf file.  Something like:

> [weaver@ioc-ued-store02 ~]$ cat /etc/modprobe.d/datadev.conf 
>     # Some sample options and what they would do
>     # Memory map dma buffers (cfgMode=2) of size 1310720 bytes
>     options datadev cfgTxCount=4 cfgRxCount=1020 cfgSize=1310720 cfgMode=2

  

## KCU1500 Firmware

The PGP card firmware is loaded as follows:

drp-ued-cmp001 - Lcls2XlinxKcu1500Pgp3_6 - Epix readouit

drp-ued-cmp002 - DrpTDet - Timing, PVADetector, ...

  

  

  

  
