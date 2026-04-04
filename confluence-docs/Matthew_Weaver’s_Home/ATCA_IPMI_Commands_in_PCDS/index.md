---
title: "ATCA/IPMI Commands in PCDS"
confluence_page_id: "388826239"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=388826239"
version: 2
last_modified: "2023-06-23T07:35:28.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > ATCA/IPMI Commands in PCDS"
---

The IPMI tools for accessing and configuring ATCA boards have been
copied to the /reg/g/pcds/ filesystem for use in LCLS PCDS.  The
environment is obtained by

> [weaver@psdev03 ~]$ source /reg/g/pcds/package/IPMC/env.csh 

Now, the commands for ATCA management are available as described in

For example, the timing fanout configurations in TMO can be queried by

> \[weaver@psdev03 ~\]\$ tfo_dump --xpt shm-tmo-daq01/6  
> ================================================================================  
> \| SFP \| Bank \| Out0 \| Out1 \| Out2 \| Out3 \|                    
>                 \|  
> ================================================================================  
> \| XPT \|   0  \|  0x2 \|  0x2 \|  0x2 \|  0x2 \|                    
>                 \|  
> \| XPT \|   1  \|  0x0 \|  0x0 \|  0x0 \|  0x0 \|                    
>                 \|  
> --------------------------------------------------------------------------------  
> ================================================================================  
> \[weaver@psdev03 ~\]\$ tfo_dump --xpt shm-tmo-daq01/7  
> ================================================================================  
> \| SFP \| Bank \| Out0 \| Out1 \| Out2 \| Out3 \|                    
>                 \|  
> ================================================================================  
> \| XPT \|   0  \|  0x2 \|  0x2 \|  0x2 \|  0x2 \|                    
>                 \|  
> \| XPT \|   1  \|  0x0 \|  0x0 \|  0x0 \|  0x0 \|                    
>                 \|  
> --------------------------------------------------------------------------------

which indicates both fanouts are configured for standard LCLS-2 timing
only; i.e. all ports forward the LCLS2 timing present at the IN0 port.
