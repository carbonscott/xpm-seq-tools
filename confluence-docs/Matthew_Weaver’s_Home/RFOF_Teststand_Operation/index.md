---
title: "RFOF Teststand Operation"
confluence_page_id: "311536926"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=311536926"
version: 2
last_modified: "2021-06-18T16:06:28.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > RFOF Teststand Operation"
---

## ATCA Carrier Firmware 

(github lcls2-rfOvrFbr project)

UDP server port providing per pulse waveforms of downconverted amplitude
and phase at 17 MHz sampling for 4 ADC channels {RFREF, FWD, REV, END}

  

## Software

controlGUI

Example

> (base) weaver@lcls-dev3 \$
> /afs/slac/g/lcls/package/cpsw/controlGUI/R4.1.0/start_control_server.sh
>
> Looking for CPU kernel type... non-RT kernel, using rhel6-x86_64
>
> Tar file not found!
>
> usage: start_control_server.sh -t \<yaml.tar.gz\> \[-a \<ip_addr\>\]
> \[-d \<defaults.xml\>\]
>
> -t \<yaml.tar.gz\> : tar file with yaml defintions
>
> -a \<ip_addr\> : target ip address (optional)
>
> -d \<defaults.xml\> : path to XML defaults file (optional)
>
>   

rfof_readout.cc is a program to readout DAQ mux and initialize
registers.  controlGUI used to provide a mechanism for loading defaults,
which cpswTreeGui does not do.

> /afs/slac/u/ec/weaver/vol1/rfof/src/O.buildroot-2019.08-x86_64/rfof_readout
> -a 10.0.2.104 -y
> /tmp/Lcls2rfOvrFbrBpEth_project.yaml/000TopLevel.yaml,mmio/AmcCarrierCore/AmcCarrierBsa,strm/AmcCarrierDRAM/dram
> -Y
> /afs/slac/u/ec/weaver/projects/lcls2-rfOvrFbr/firmware/targets/Lcls2rfOvrFbrBpEth/config/defaultsRFOF.yaml
>
> fixup
>
> WARNING: (YamlPreprocessor) \#once line lacks a 'tag' -- in :
> /tmp/Lcls2rfOvrFbrBpEth_project.yaml/000TopLevel.yaml (will use
> filename for now but future version may escalate to ERROR)  
> WARNING CDevImpl::processYamlConfig('load') -- unexpected YAML node
> @line 245, col 18 (key referenceChannel not found) -- IGNORING
>
> AmcCarrierYaml  
> dram array is (536870912,64)  
> continue
>
> Buff Start End Write Trigger sec nsec Done Full Empt Erro  
> 0000 000000000 000800000 000000000 000000000 - X - X -  
> 0001 020000000 020800000 000000000 000000000 - X - X -  
> 0002 040000000 040800000 000000000 000000000 - X - X -  
> 0003 060000000 060800000 000000000 000000000 - X - X -  
> 0000 080000000 080800000 000000000 000000000 - X - X -  
> 0001 0a0000000 0a0800000 000000000 000000000 - X - X -  
> 0002 0c0000000 0c0800000 000000000 000000000 - X - X -  
> 0003 0e0000000 0e0800000 000000000 000000000 - X - X -
>
>   

cpswTreeGui is a graphical interface to all firmware registers.

Example

> ssh lcls-dev3
>
> bash  
> source ~ernesto/.bashrc
>
> /afs/slac/g/lcls/package/cpsw/cpswTreeGUI/R1.2.0/start.sh --help  
> Start the cpswTreeGUI with an rssi_bridge on a remote CPU.
>
> usage: start.sh \[-S\|--shelfmanager \<shelfmanager_name\> -N\|--slot
> \<slot_number\>\]  
> \[-a\|--addr \<FPGA_IP\>\] -c\|--cpu \<cpu_name\> \[-y\|--yaml
> \<YAML_file\>\]  
> \[-t\|--tar \<tarball_file\>\]  
> -S\|--shelfmanager \<shelfmanager_name\> : ATCA shelfmanager node name
> or IP address. Must be used with -N.  
> -N\|--slot \<slot_number\> : ATCA crate slot number. Must be used with
> -S.  
> -a\|--addr \<FPGA_IP\> : FPGA IP address. If defined, -S and -N are
> ignored.  
> -c\|--cpu \<cpu_name\> : The remote CPU node name.  
> -y\|--yaml \<YAML_file\> : Path to the top level YAML file.If defined,
> -t will be ignored.  
> -t\|--tar \<tarball_file\> : Path to the YAML tarball file. Must be
> defined is -y is not defined.  
> -s\|--enable-streams : Enable all streams  
> -h\|--help : Show this message.
>
> (base) weaver@lcls-dev3 \$
> /afs/slac/g/lcls/package/cpsw/cpswTreeGUI/R1.2.0/start.sh --addr
> 10.0.2.104 --cpu cpu-b084-sp12 --tar
> /afs/slac/u/ec/weaver/projects/lcls2-rfOvrFbr/firmware/targets/Lcls2rfOvrFbrBpEth/images/Lcls2rfOvrFbrBpEth-0x00000006-20210511122556-weaver-46bdb8b.cpsw.tar.gz
>
> Checking YAML file... Top level YAML file not defined!  
> Checking tarball file... Tarball file found. Extracting it to
> '/tmp/weaver/cpswTreeGUI_yaml'  
> Top level YAML file found:
> /tmp/weaver/cpswTreeGUI_yaml/000TopLevel.yaml  
> Verifying if CPU is online... CPU is online.  
> Looking for CPU kernel type... sh: /usr/bin/xauth: not found  
> RT kernel detected.  
> Looking for Buildroot version... buildroot-2019.08  
> Checking FPGA IP address... IP address was defined. Ignoring
> shelfmanager and slot number.  
> FPGA IP: 10.0.2.104  
> Checking connection between CPU and FPGA... Connection OK.  
> Verifying if rssi_bridge is already running... sh: /usr/bin/xauth: not
> found  
> No rssi_bridge was found  
> Starting rssi_brdige in an screen session... sh: /usr/bin/xauth: not
> found  
> sh: /usr/bin/xauth: not found  
> Done!. It is now running in the screen session
> 'rssi_bridge_10.0.2.104' in 'cpu-b084-sp12'  
> Starting the GUI...
>
> QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to
> '/tmp/runtime-weaver'  
> WARNING: (YamlPreprocessor) \#once line lacks a 'tag' -- in :
> /tmp/weaver/cpswTreeGUI_yaml/000TopLevel.yaml (will use filename for
> now but future version may escalate to ERROR)  
> Fixing IP address; setting to 10.0.2.104
>
> SRP Node found: Stream0/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream1/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream2/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream3/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream4/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream5/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream6/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> SRP Node found: Stream7/at/SRP/protocolVersion SRP_UDP_NONE --
> disabling
>
> libGL error: No matching fbConfigs or visuals found  
> libGL error: failed to load driver: swrast
>
>   

Initial setup includes verifying the timing interface, AppTopJesd
resets, LlrfPll locks (clock,lo)

  

*[rfof_record.cc](http://rfof_record.cc)* process configures waveform
sampling, receives data, records to file, and forwards to TCP
connections from remote hosts.

Example

> ssh lcls-dev3
>
> ssh laci@cpu-b084-sp12
>
> cd /afs/slac/u/ec/weaver/vol1/rfof/src/
>
> source ./setpath.sh
>
> ./O.buildroot-2019.08-x86_64/rfof_record -h  
> Usage: 0x7ffe9c54da1c -a \<IP addr\> \[options\]  
> Options: -p \<port\> : Connect to HPS port (default 8195)  
> -i \<intf/IP\> : Listen for TCP connections on intf  
> -f \<filename\> : Record to filename (default no recording)  
> -S : Simulate data  
> -R \<rate\> : Trigger rate  
> -C \<chan,delay,width\> : Configure channel  
>
> ./O.buildroot-2019.08-x86_64/rfof_record -a 10.0.2.104 -i eth4 -R 2 -C
> 0,100,100 -f /tmp/rfof_record.dat
>
> \[ laci@cpu-b084-sp12\]\$ ./O.buildroot-2019.08-x86_64/rfof_record -a
> 10.0.2.104 -i eth4 -R 2 -C  
> 0,100,100 -C 1,100,100  
> Using interface eth4 (134.79.217.86)  
> Packets 20.41 kHz: Size 1.96 MBps ( 96.08 B/pkt): Events 20.41 kHz  
> Packets 20.41 kHz: Size 1.96 MBps ( 96.09 B/pkt): Events 20.41 kHz  
> Packets 20.41 kHz: Size 1.96 MBps ( 96.20 B/pkt): Events 20.41 kHz  
> Packets 20.41 kHz: Size 1.96 MBps ( 96.17 B/pkt): Events 20.41 kHz  
> Packets 20.41 kHz: Size 1.96 MBps ( 96.14 B/pkt): Events 20.41 kHz  

*rfof_readout.py, rfof_analysis.py* scripts makes TCP connection and
updates pyqtgraph plots to monitor the acquisition.

Example

> cd /afs/slac/u/ec/weaver/vol1/rfof/scripts/  
>
> bash  
> \[weaver@lcls-dev3 scripts\]\$ source setup.sh  
> \[weaver@lcls-dev3 scripts\]\$ python rfof_readout.py --help  
> usage: rfof_readout.py \[-h\] \[--host HOST\] \[--port PORT\]
>
> plot rfof raw data
>
> optional arguments:  
> -h, --help show this help message and exit  
> --host HOST host  
> --port PORT port
>
>   
>
> \[weaver@lcls-dev3 scripts\]\$ python rfof_readout.py --host
> cpu-b084-sp12 --port 8100
