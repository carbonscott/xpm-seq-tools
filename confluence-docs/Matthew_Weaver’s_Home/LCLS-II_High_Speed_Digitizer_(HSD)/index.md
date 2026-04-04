---
title: "LCLS-II High Speed Digitizer (HSD)"
confluence_page_id: "268371589"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=268371589"
version: 2
last_modified: "2024-01-10T13:00:14.848-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > LCLS-II High Speed Digitizer (HSD)"
---

The digitizer is the Abaco FMC134 hosted on the Abaco PC821 PCI-express
board.  The ADCs are readout via the JESD208b interface to the PC821
Xilinx KCU085 FPGA.

One special adaptation is the direct connection of the timing reference
clock extracted by the FPGA to the ADC clock tree circuit.  It is done
by a rework of the board to add the connection (thin red wire in image)
from the primary FMC connector (on the mezzanine card) to the CI front
panel connector.

The wire is on FMC connector \#H23, Xilinx KCU085 \#AE28.

The Abaco PC821 (or PC820) carrier board has two FireFly connectors that
we use for carrying the data to two 40Gb QSFP output links on a
neighboring PCIe board.
