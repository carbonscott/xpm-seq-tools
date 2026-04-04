---
title: "Programming HSD Firmware in LCLS Hutches"
confluence_page_id: "332667402"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=332667402"
version: 15
last_modified: "2026-01-08T14:36:57.072-08:00"
author: "Melchiorri, Riccardo"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Programming HSD Firmware in LCLS Hutches"
---

## Using PCIE

checkout latest version of pgp-pcie-apps  
*git clone <git@github.com>:slaclab/pgp-pcie-apps  
cd pgp-pcie-apps  
git submodule update --init firmware/submodules  
  
cd software  
python ./scripts/updatePcieFpga.py --type BPI --dev /dev/datadev_1b
--path ~weaver/mcs/hsd  *

Use different values of datadev depending on the card to used and select
the firmware to be updated.

## Using JTAG

attach xilinx jtag usb cable to daq-tmo-hsd-01 usb port (because the
xilinx usb udev rules are on this machine)

stop all hsdioc processes on daq-tmo-hsd-01 (to prevent machine from
inconveniently rebooting during programming)

  

- ssh pslab04 (or psbuild-rhel7)
- source
  /afs/slac/g/reseng/xilinx/vivado_2018.3/Vivado/2018.3/settings64.sh
- vivado &
- ssh -L 3121:daq-tmo-hsd-01:3121 daq-tmo-hsd-01
- /reg/common/package/xilinx/Vivado_2018.3/HWSRVR/2018.3/bin/hw_server
  (in hsd-01)

  

In vivado window,

- open hardware manager
- autoconnect (to local server)
- add configuration memory device to xkcu085 fpga by right clicking on
  it
- choose s29gl01gs-bpi-x16 and OK
  (<span style="color:var(--ds-text,#333333);">mt25qu512-spi-x1_x2_x4_x8
  in case of a
  KCU1500;</span> <span style="color:var(--ds-text,#333333);">mt25qu01g-spi-x1_x2_x4
  in case of c1100)</span>
- Click OK to the GUI that appears
- choose .mcs file and voila

  

If kcu085 not present, check if there is another ssh bridge that is
pointing to another computer.

  

If you need to use another machine in place of daq-tmo-hsd-01, the
following udev rules must be copied (with sudo privilege):

    /etc/udev/rules.d/52-uart-usb.rules
    /etc/udev/rules.d/52-xilinx-digilent-usb.rules
    /etc/udev/rules.d/52-xilinx-pcusb.rules

and then execute  
/sbin/udevadm control --reload-rules  
if device cannot be detected, then reboot the node and try again  
  
In the case one wants to update the firmware in a c1100

##  Running Vivado in LCLS Prod

- ssh mcclogin
- source
  /afs/slac/g/reseng/xilinx/vivado_2018.3/Vivado/2018.3/settings64.sh
- vivado &
- ssh -L 2542:cpu-sys0-sp01:2542 laci@cpu-sys0-sp01
- tprxvc -p 2542
- Use autoconnect in Vivado and then add XVC to cpu-sys0-sp01:2542

  
