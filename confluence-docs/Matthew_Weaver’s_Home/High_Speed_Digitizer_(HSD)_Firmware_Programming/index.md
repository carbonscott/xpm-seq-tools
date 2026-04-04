---
title: "High Speed Digitizer (HSD) Firmware Programming"
confluence_page_id: "383913845"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=383913845"
version: 1
last_modified: "2023-05-11T16:23:27.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > High Speed Digitizer (HSD) Firmware Programming"
---

Connect a Xilinx JTAG programming pod to the JTAG header on the PC820
carrier board.

On the machine hosting the JTAG programmer, launch vivado.

Within Vivado, open the Hardware Manager and navigate to the JTAG
programmer.

Open the Xilnx Kintex Ultrascale FPGA target and "Add Configuration
Memory Device".

The memory part is s29gl01gs... 

When asked to program now, say "yes".

Choose the firmware image downloaded from the following instructions. 
Once complete, power cycle the board.

## Locating the current firmware image

The firmware image can be found in github within the slaclab/l2si-hsd
repo.

Look at the releases on the right side of the page and choose the most
recent Patch Release.

The image name is

|                  |                      |
|------------------|----------------------|
| Application      | Image Name           |
| DAQ              | hsd_6400m-0\*.mcs    |
| Controls LCLS-I  | hsd_6400m_nc-0\*.mcs |
| Controls LCLS-II | hsd_6400m_sc-0\*.mcs |

  

  
