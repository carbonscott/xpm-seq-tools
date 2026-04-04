---
title: "TPR DMA / Kernel Loop"
confluence_page_id: "436570203"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=436570203"
version: 1
last_modified: "2024-03-19T13:30:53.960-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > TPR DMA / Kernel Loop"
---

TPR software behaves differently on accelerator controls machines versus
pcds daq machines (and likely pcds controls machines).  On accelerator
controls machines, enabling the DMA for timestamp readout causes a
stream of unending messages from the kernel module complaining about
invalid DMA contents.  On pcds machines, the DMA messages appear
properly formed and terminate when disabled. 

I think I've seen evidence that there is a PCIe error in the kernel log
file preceding the string of kernel messages.

<span style="color: rgb(29,28,29);">\[1410583.032902\] tpr: unexpected
event dma size 0000005c(00000008)...truncating.</span>  
<span style="color: rgb(29,28,29);">\[1410583.032905\] tpr: unexpected
event dma size 0000005c(00000008)...truncating.</span>  
<span style="color: rgb(29,28,29);">\[1410583.032908\] tpr: unexpected
event dma size 0000005c(00000008)...truncating.</span>

PCIe device settings

<table>
<tbody>
<tr>
<th scope="col">cpu-b084-sp16</th>
<th scope="col">daq-tst-dev06</th>
</tr>
&#10;<tr>
<td>04:00.0 Signal processing controller: SLAC National Accelerator Lab
PPA-REG Device 2011<br />
    Subsystem: SLAC National Accelerator Lab PPA-REG Device 2011<br />
    Control: I/O+ Mem+ BusMaster+ SpecCycle- MemWINV- VGASnoop- <span
style="color: rgb(255,0,0);">ParErr- </span>Stepping- SERR+ FastB2B-
DisINTx-<br />
    Status: Cap+ 66MHz- UDF- FastB2B- ParErr- DEVSEL=fast &gt;TAbort-
&lt;TAbort- &lt;MAbort- &gt;SERR- &lt;PERR- INTx-<br />
    Latency: 0, Cache Line Size: 32 bytes<br />
    Interrupt: pin A routed to IRQ 29<br />
    Region 0: Memory at fb800000 (32-bit, non-prefetchable)
[size=1M]<br />
    Region 1: Memory at fb700000 (32-bit, non-prefetchable)
[size=1M]<br />
    Region 4: Memory at fb900000 (32-bit, non-prefetchable)
[size=4K]<br />
    Capabilities: [40] Power Management version 3<br />
        Flags: PMEClk- DSI- D1- D2- AuxCurrent=0mA
PME(D0-,D1-,D2-,D3hot-,D3cold-)<br />
        Status: D0 NoSoftRst+ PME-Enable- DSel=0 DScale=0 PME-<br />
    Capabilities: [48] MSI: Enable- Count=1/1 Maskable- 64bit+<br />
        Address: 0000000000000000  Data: 0000<br />
    Capabilities: [60] Express (v2) Endpoint, MSI 00<br />
        DevCap:    MaxPayload 512 bytes, PhantFunc 0, Latency L0s
&lt;64ns, L1 &lt;1us<br />
            ExtTag- AttnBtn- AttnInd- PwrInd- RBE+ FLReset-
SlotPowerLimit 0.000W<br />
        DevCtl:    Report errors: <span
style="color: rgb(255,0,0);">Correctable-</span> <span
style="color: rgb(255,0,0);">Non-Fatal- Fatal-</span> Unsupported-<br />
            <span style="color: rgb(255,0,0);">RlxdOrd-</span> ExtTag-
PhantFunc- AuxPwr- NoSnoop+<br />
            MaxPayload 256 bytes, <span
style="color: rgb(255,0,0);">MaxReadReq 4096 bytes</span><br />
        DevSta:    CorrErr+ UncorrErr- FatalErr- UnsuppReq- AuxPwr-
TransPend-<br />
        LnkCap:    Port #0, Speed 2.5GT/s, Width x4, ASPM L0s, Exit
Latency L0s unlimited<br />
            ClockPM- Surprise- LLActRep- BwNot- ASPMOptComp-<br />
        LnkCtl:    ASPM Disabled; RCB 64 bytes Disabled- <span
style="color: rgb(255,0,0);">CommClk+</span><br />
            ExtSynch- ClockPM- AutWidDis- BWInt- AutBWInt-<br />
        LnkSta:    Speed 2.5GT/s, Width x4, TrErr- Train- SlotClk+
DLActive- BWMgmt- ABWMgmt-<br />
        DevCap2: Completion Timeout: Range A, TimeoutDis-, LTR-, OBFF
Not Supported<br />
             AtomicOpsCap: 32bit- 64bit- 128bitCAS-<br />
        DevCtl2: Completion Timeout: 50us to 50ms, TimeoutDis-, LTR-,
OBFF Disabled<br />
             <span style="color: rgb(255,0,0);">AtomicOpsCtl:
ReqEn-</span><br />
        LnkCtl2: Target Link Speed: 2.5GT/s, EnterCompliance-
SpeedDis-<br />
             Transmit Margin: Normal Operating Range,
EnterModifiedCompliance- ComplianceSOS-<br />
             Compliance De-emphasis: -6dB<br />
        LnkSta2: Current De-emphasis Level: -3.5dB,
EqualizationComplete-, EqualizationPhase1-<br />
             EqualizationPhase2-, EqualizationPhase3-,
LinkEqualizationRequest-<br />
    Capabilities: [100 v1] Device Serial Number
00-5c-c4-c9-52-29-08-5c<br />
    Kernel driver in use: tpr</td>
<td>3e:00.0 Signal processing controller: SLAC National Accelerator Lab
PPA-REG Device 2011<br />
    Subsystem: SLAC National Accelerator Lab PPA-REG Device 2011<br />
    Control: I/O+ Mem+ BusMaster+ SpecCycle- MemWINV- VGASnoop- <span
style="color: rgb(255,0,0);">ParErr+</span> Stepping- SERR+ FastB2B-
DisINTx-<br />
    Status: Cap+ 66MHz- UDF- FastB2B- ParErr- DEVSEL=fast &gt;TAbort-
&lt;TAbort- &lt;MAbort- &gt;SERR- &lt;PERR- INTx-<br />
    Latency: 0, Cache Line Size: 32 bytes<br />
    Interrupt: pin A routed to IRQ 34<br />
    NUMA node: 0<br />
    Region 0: Memory at b8100000 (32-bit, non-prefetchable)
[size=1M]<br />
    Region 1: Memory at b8000000 (32-bit, non-prefetchable)
[size=1M]<br />
    Region 4: Memory at b8200000 (32-bit, non-prefetchable)
[size=4K]<br />
    Capabilities: [40] Power Management version 3<br />
        Flags: PMEClk- DSI- D1- D2- AuxCurrent=0mA
PME(D0-,D1-,D2-,D3hot-,D3cold-)<br />
        Status: D0 NoSoftRst+ PME-Enable- DSel=0 DScale=0 PME-<br />
    Capabilities: [48] MSI: Enable- Count=1/1 Maskable- 64bit+<br />
        Address: 0000000000000000  Data: 0000<br />
    Capabilities: [60] Express (v2) Endpoint, MSI 00<br />
        DevCap:    MaxPayload 512 bytes, PhantFunc 0, Latency L0s
&lt;64ns, L1 &lt;1us<br />
            ExtTag- AttnBtn- AttnInd- PwrInd- RBE+ FLReset-
SlotPowerLimit 25.000W<br />
        DevCtl:    Report errors: <span
style="color: rgb(255,0,0);">Correctable+</span> <span
style="color: rgb(255,0,0);">Non-Fatal+ Fatal+</span> Unsupported-<br />
            <span style="color: rgb(255,0,0);">RlxdOrd+</span> ExtTag-
PhantFunc- AuxPwr- NoSnoop+<br />
            MaxPayload 256 bytes, <span
style="color: rgb(255,0,0);">MaxReadReq 512 bytes</span><br />
        DevSta:    CorrErr+ UncorrErr- FatalErr- UnsuppReq- AuxPwr-
TransPend-<br />
        LnkCap:    Port #0, Speed 2.5GT/s, Width x4, ASPM L0s, Exit
Latency L0s unlimited, <span style="color: rgb(255,0,0);">L1
unlimited</span><br />
            ClockPM- Surprise- LLActRep- BwNot- ASPMOptComp-<br />
        LnkCtl:    ASPM Disabled; RCB 64 bytes Disabled- <span
style="color: rgb(255,0,0);">CommClk-</span><br />
            ExtSynch- ClockPM- AutWidDis- BWInt- AutBWInt-<br />
        LnkSta:    Speed 2.5GT/s, Width x4, TrErr- Train- SlotClk+
DLActive- BWMgmt- ABWMgmt-<br />
        DevCap2: Completion Timeout: Range A, TimeoutDis-, LTR-, OBFF
Not Supported<br />
        DevCtl2: Completion Timeout: 50us to 50ms, TimeoutDis-, LTR-,
OBFF Disabled<br />
        LnkCtl2: Target Link Speed: 2.5GT/s, EnterCompliance-
SpeedDis-<br />
             Transmit Margin: Normal Operating Range,
EnterModifiedCompliance- ComplianceSOS-<br />
             Compliance De-emphasis: -6dB<br />
        LnkSta2: Current De-emphasis Level: -3.5dB,
EqualizationComplete-, EqualizationPhase1-<br />
             EqualizationPhase2-, EqualizationPhase3-,
LinkEqualizationRequest-<br />
    Capabilities: [100 v1] Device Serial Number
00-1c-c4-c9-52-29-08-5c<br />
    Kernel driver in use: tpr<br />
    Kernel modules: tpr</td>
</tr>
<tr>
<td>processor    : 5<br />
vendor_id    : GenuineIntel<br />
cpu family    : 6<br />
model        : 86<br />
model name    : Intel(R) Xeon(R) CPU D-1528 @ 1.90GHz<br />
stepping    : 3<br />
microcode    : 0x7000012<br />
cpu MHz        : 1466.650<br />
cache size    : 9216 KB<br />
physical id    : 0<br />
siblings    : 6<br />
core id        : 5<br />
cpu cores    : 6<br />
apicid        : 10<br />
initial apicid    : 10<br />
fpu        : yes<br />
fpu_exception    : yes<br />
cpuid level    : 20<br />
wp        : yes<br />
flags        : fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca
cmov pat pse36 clflush dts acpi mmx fxsr sse sse2 ss ht tm pbe syscall
nx pdpe1gb rdtscp lm constant_tsc arch_perfmon pebs bts rep_good nopl
xtopology nonstop_tsc <span style="color: rgb(255,0,0);">cpuid</span>
aperfmperf pni pclmulqdq dtes64 monitor ds_cpl vmx smx est tm2 ssse3
sdbg fma cx16 xtpr pdcm pcid dca sse4_1 sse4_2 x2apic movbe popcnt
tsc_deadline_timer aes xsave avx f16c rdrand lahf_lm abm 3dnowprefetch
<span style="color: rgb(255,0,0);">cpuid_fault</span> epb cat_l3 cdp_l3
<span style="color: rgb(255,0,0);">invpcid_single pti </span>intel_ppin
<span style="color: rgb(255,0,0);">ibrs ibpb stibp
</span>tpr_shadow<span style="color: rgb(255,0,0);"> </span>vnmi
flexpriority ept vpid fsgsbase tsc_adjust bmi1 hle avx2 smep bmi2 erms
invpcid rtm cqm rdt_a rdseed adx smap intel_pt xsaveopt cqm_llc
cqm_occup_llc cqm_mbm_total cqm_mbm_local dtherm arat pln pts<br />
<span style="color: rgb(255,0,0);">bugs        : cpu_meltdown spectre_v1
spectre_v2 spec_store_bypass l1tf mds swapgs</span><br />
bogomips    : 3790.98<br />
clflush size    : 64<br />
cache_alignment    : 64<br />
address sizes    : 46 bits physical, 48 bits virtual<br />
power management:</td>
<td>processor    : 31<br />
vendor_id    : GenuineIntel<br />
cpu family    : 6<br />
model        : 85<br />
model name    : Intel(R) Xeon(R) Silver 4110 CPU @ 2.10GHz<br />
stepping    : 4<br />
microcode    : 0x2000043<br />
cpu MHz        : 2101.000<br />
cache size    : 11264 KB<br />
physical id    : 1<br />
siblings    : 16<br />
core id        : 7<br />
cpu cores    : 8<br />
apicid        : 31<br />
initial apicid    : 31<br />
fpu        : yes<br />
fpu_exception    : yes<br />
cpuid level    : 22<br />
wp        : yes<br />
flags        : fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca
cmov pat pse36 clflush dts acpi mmx fxsr sse sse2 ss ht tm pbe syscall
nx pdpe1gb rdtscp lm constant_tsc art arch_perfmon pebs bts rep_good
nopl xtopology nonstop_tsc aperfmperf <span
style="color: rgb(255,0,0);">eagerfpu</span> pni pclmulqdq dtes64
monitor ds_cpl vmx smx est tm2 ssse3 sdbg fma cx16 xtpr pdcm pcid dca
sse4_1 sse4_2 x2apic movbe popcnt tsc_deadline_timer aes xsave avx f16c
rdrand lahf_lm abm 3dnowprefetch epb cat_l3 cdp_l3 intel_ppin <span
style="color: rgb(255,0,0);">intel_pt</span> mba tpr_shadow vnmi
flexpriority ept vpid fsgsbase tsc_adjust bmi1 hle avx2 smep bmi2 erms
invpcid rtm cqm <span style="color: rgb(255,0,0);">mpx</span> rdt_a
<span style="color: rgb(255,0,0);">avx512f avx512dq </span>rdseed adx
smap clflushopt clwb avx512cd avx512bw avx512vl xsaveopt xsavec xgetbv1
cqm_llc cqm_occup_llc cqm_mbm_total cqm_mbm_local ibpb ibrs stibp dtherm
ida arat pln pts pku ospke spec_ctrl intel_stibp<br />
bogomips    : 4205.40<br />
clflush size    : 64<br />
cache_alignment    : 64<br />
address sizes    : 46 bits physical, 48 bits virtual<br />
power management:</td>
</tr>
</tbody>
</table>
