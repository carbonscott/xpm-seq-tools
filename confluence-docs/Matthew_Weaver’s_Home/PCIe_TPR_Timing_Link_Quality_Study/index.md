---
title: "PCIe TPR Timing Link Quality Study"
confluence_page_id: "498172097"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=498172097"
version: 2
last_modified: "2024-08-09T10:22:34.895-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > PCIe TPR Timing Link Quality Study"
---

It's been observed that the timing links in all PCIe TPRs in LCLS PROD
transition into a continued state of failure simultaneously at an
occurrence rate of \< 1/week.  In this failure mode, receive errors
induce the reset state machine to attempt recovery several times a
second with only short duration success.  Devices running IOC software
recover successfully by switching the timing mode from SC to NC and back
again.  The cpu-sys0-sp01 TPR does not currently run an IOC.  Switching
timing modes via command-line tools does not induce a recovery.  

A new firmware image was created with Xilinx integrated logic analyzer
modules to study the receive link error detection and reset state
machine.  The firmware also incorporates the debug wrapper for accessing
and controlling the ILA modules through the Axi-Lite to JTAG interface.
 Xilinx Virtual Cable (XVC) software was integrated into the TPR
standalone software to access the JTAG interface over PCIe.  Vivado can
then be used to trigger and analyze the signal waveforms. 

## Running Vivado in LCLS Prod

- ssh mcclogin
- source
  /afs/slac/g/reseng/xilinx/vivado_2018.3/Vivado/2018.3/settings64.sh
- vivado &
- ssh -L 2542:cpu-sys0-sp01:2542 laci@cpu-sys0-sp01
- tprxvc -p 2542
- Use autoconnect in Vivado and then add XVC to cpu-sys0-sp01:2542

  

An example view from Vivado for a triggered receive link error is shown
below:

The link recovered spontaneously and has not seen another link error in
over 21 hours.  The link had been in continued error state for the
previous 15 days.

  

## Link Quality Scan

It's possible to use the internal diagnostics in the TPR transceiver to
scan the link "eye" and extrapolate to the expected bit error rate. 
Such a scan is shown below:

The scan on the left is for a TPR in B84 Lab3.  The scan on the right is
for the cpu-sys0-sp01 TPR.  Note that the scan is limited in
statistics.  The scan hangs on cpu-sys0-sp01 once the statistics
prescale increments above 1.  The same scan on cpu-b084-sp01 and
cpu-b084-sp12 (same OS, same CPU model) succeeds above prescales of 1. 
Another board in prod (cpu-dasel-mg02) also hangs for prescale above 1.
