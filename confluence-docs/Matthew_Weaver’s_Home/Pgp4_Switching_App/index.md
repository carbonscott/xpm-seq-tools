---
title: "Pgp4 Switching App"
confluence_page_id: "353757482"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=353757482"
version: 1
last_modified: "2022-08-16T11:59:30.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Pgp4 Switching App"
---

 \[weaver@ctl-las-lhn-sp01 ~\]\$ lspci \| grep SLAC  
41:00.0 Signal processing controller: SLAC National Accelerator Lab
TID-AIR AXI Stream DAQ PCIe card  
\[weaver@ctl-las-lhn-sp01 ~\]\$ cat /proc/datadev_0  
-------------- Axi Version ----------------  
     Firmware Version : 0x2000100  
           ScratchPad : 0x0  
        Up Time Count : 3808  
            Device ID : 0x0  
             Git Hash : edb729b3ce90e91f260ee403ee56ebe429e4143f  
            DNA Value : 0x0000000040020001814bdfa614314045  
         Build String : SlacPgpCardG4Pgp4_6Gbps_lockerapp: Vivado
v2022.1, rdsrv300 (Ubuntu 20.04.1 LTS), Built Thu 11 Aug 2022 10:21:40
AM PDT by weaver  
  
I see that this IOC is connecting to lane 0 (good)  
lasioc    3080     1  0 12:13 ?        00:00:00
/reg/g/pcds/pkg_mgr/release/procServ/2.8.0-1.2.0/rhel7-x86_64/bin/procServ
--logfile /reg/d/iocData/ioc-las-lhn-pgpw8-01/iocInfo/ioc.log --name
ioc-las-lhn-pgpw8-01 --allow --coresize 0 --savelog 30001
/reg/g/pcds/pyps/config/las/iocmanager/startProc ioc-las-lhn-pgpw8-01
30001 las ./st.cmd  
  
  
I can run the python/rogue software to view the board and control its
switching:\[weaver@ctl-las-lhn-sp01 software\]\$ pwd

/cds/home/w/weaver/pgp-pcie-apps/software  
\[weaver@ctl-las-lhn-sp01 software\]\$ bash  
This script is obsolete: bash  
Please use /reg/g/pcds/setup/epicsenv-cur.sh instead.  
This script is obsolete: bash  
Please use /reg/g/pcds/setup/pcds_shortcuts.sh instead.  
bash-4.2\$ source setup_l2si.sh  
(ps-4.5.5) bash-4.2\$ python scripts/LockerAppTesting.py --help  
Rogue/pyrogue version v5.9.3. <https://github.com/slaclab/rogue>  
usage: LockerAppTesting.py \[-h\] \[--dev DEV\] \[--numLane NUMLANE\]  
                           \[--numVc NUMVC\] \[--version VERSION\]
\[--swRx SWRX\]  
                           \[--swTx SWTX\] \[--prbsWidth PRBSWIDTH\]  
                           \[--pollEn POLLEN\] \[--initRead INITREAD\]  
                           \[--boardType BOARDTYPE\]

optional arguments:  
  -h, --help            show this help message and exit  
  --dev DEV             path to device  
  --numLane NUMLANE     \# of DMA Lanes  
  --numVc NUMVC         \# of VC (virtual channels)  
  --version VERSION     PGP Protocol Version  
  --swRx SWRX           Enable read all variables at start  
  --swTx SWTX           Enable read all variables at start  
  --prbsWidth PRBSWIDTH  
                        \# of DMA Lanes  
  --pollEn POLLEN       Enable auto-polling  
  --initRead INITREAD   Enable read all variables at start  
  --boardType BOARDTYPE  
                        define the type of PCIe card, used to select
I2C  
                        mapping. Options: \[none or SlacPgpCardG4,
Kcu1500,  
                        etc\]

  
(ps-4.5.5) bash-4.2\$ python scripts/LockerAppTesting.py --numLane 8
--numVc 2 --swRx False --swTx False

Rogue/pyrogue version v5.9.3. <https://github.com/slaclab/rogue>  
Start: Started zmqServer on ports 9103-9105  
ZmqClient::setTimeout: Setting timeout to 1000 msecs, waitRetry = 1  
Connected to pciServer at localhost:9103  
Running GUI. Close window, hit cntrl-c or send SIGTERM to 5345 to exit.

  
The branch under "Locker" shows the switch control registers and the
byte-slicing registers.  The registers are described in
~weaver/pgp-pcie-apps/software/scripts/LockerAppTesting.py.

The registers are detailed below

<table>
<tbody>
<tr>
<th>Name</th>
<th>Address</th>
<th>Bits</th>
<th>Access</th>
<th>Description</th>
</tr>
&#10;<tr>
<td>Port{i+2}_FwdPort_Ctl</td>
<td>0x0090_0108 + 4*i</td>
<td>0:2</td>
<td>RW</td>
<td>Target lane for forwarding</td>
</tr>
<tr>
<td>Port{i+2}_FwdEnable</td>
<td>0x0090_0108 + 4*i</td>
<td>3:3</td>
<td>RW</td>
<td>Enable forwarding from pgp lane i+2</td>
</tr>
<tr>
<td>Port{i+2}_FwdPort_RO</td>
<td>0x0090_0000 + 16*i</td>
<td>0:3</td>
<td>RO</td>
<td>Target lane for forwarding</td>
</tr>
<tr>
<td>Port{i+2}_FwdState</td>
<td>0x0090_0004 + 16*i</td>
<td>0:3</td>
<td>RO</td>
<td>Current state of forwarding ( 0=Idle, 1=Forwarding, 2=Dropping
)</td>
</tr>
<tr>
<td>Port{i+2}_PacketsFwd</td>
<td>0x0090_0008 + 16*i</td>
<td>0:31</td>
<td>RO</td>
<td>Number of packets forwarded</td>
</tr>
<tr>
<td>Port{i+2}_PacketsDrop</td>
<td>0x0090_000c + 16*i</td>
<td>0:31</td>
<td>RO</td>
<td>Number of packets dropped</td>
</tr>
<tr>
<td>Slice{i}_StartByte</td>
<td>0x0090_0100 + 4*i</td>
<td>0:15</td>
<td>RW</td>
<td><p>Forward packets to target pgp lane i starting at byte X.<br />
Meant to position the feedback value at the beginning of the
packet,<br />
so the target would not have to parse the packets.  Only 8 bytes are
forwarded.</p></td>
</tr>
<tr>
<td>Slice{I}_State</td>
<td>0x0090_0060 + 16*i</td>
<td>0:1</td>
<td>RO</td>
<td>State of slicing ( 0=Idle, 1=Skipping to first byte, 2=Forwarding,
3=Flushing )</td>
</tr>
<tr>
<td>Slice{i}_Starts</td>
<td>0x0090_0064 + 16*i</td>
<td>0:31</td>
<td>RO</td>
<td>Packet starts seen by slicer</td>
</tr>
<tr>
<td>Slice{i}_Ends</td>
<td>0x0090_0068 + 16*i</td>
<td>0:31</td>
<td>RO</td>
<td>Packet ends seen by slicer</td>
</tr>
</tbody>
</table>
