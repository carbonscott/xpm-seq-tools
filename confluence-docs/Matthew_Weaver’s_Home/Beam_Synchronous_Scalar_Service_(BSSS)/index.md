---
title: "Beam Synchronous Scalar Service (BSSS)"
confluence_page_id: "263756551"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=263756551"
version: 4
last_modified: "2019-09-27T17:11:48.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Beam Synchronous Scalar Service (BSSS)"
---

 

## Proposal

Merge with BLD service.  Application CPU will handle differently.

For each global controls high performance system scalar on the
diagnostic bus, create the following set of EPICS scalars (BSA
definitions):

 

|         |                |
|---------|----------------|
| PV name | Event Logic\*  |
| \*SCS1H | 1Hz to SXU     |
| \*SCSTH | 10Hz to SXU    |
| \*SCSHH | 100Hz to SXU   |
| \*SCH1H | 1Hz to HXU     |
| \*SCHTH | 10Hz to HXU    |
| \*SCHHH | 100Hz to HXU   |
| \*SCUD1 | User defined 1 |
| \*SCUD2 | User defined 2 |
| \*SCUD3 | User defined 3 |

(Need a real-world PV name as an example: BPMS:UND:103:X)

- Event Logic is <u>globally</u> configurable to reflect current running
  conditions; e.g. AC synchronous or CW
  - Need a global host/HLA to hold configuration (possibly TPG IOC)

  - Configuration for each service definition (e.g. SCS1H) is standard
    timing event logic  
    ( fixed rate, AC rate, sequence bit ) x ( beam destination )

    |             |                                                      |
    |-------------|------------------------------------------------------|
    | Field       | Description                                          |
    | EventSel    | Use (FixedRate, ACRate/TSMask, or ControlSeq)        |
    | FixedRate   | (929kHz, 71kHz, 10kHz, 1kHz, ... 1Hz)                |
    | ACRate      | (60Hz, 30Hz, 10Hz, 5Hz, 1Hz) power line synchronized |
    | TSMask      | Mask of timeslots 1..6                               |
    | Destination | Mask of beam destinations or DontCare                |

  - All applications monitor this configuration and pass to HPS carrier

  - Maximum number of event logic definitions (services) is fixed by
    firmware implementation (N=9)
- Diagnostic bus contains up to 31 scalar definitions per application
  - Reuse existing BSA driver definitions for these scalars - no effort
    needed by application engineers

  - Updates are prompt - no batching of events

  - Each application contains a local configuration common to all N
    services

  - Applications sub-sample high rate data by global algorithm acting on
    global timestamp

    |  |  |
    |----|----|
    | Field | Description |
    | Channel Mask | 31-bit mask of channels to be streamed |
    | Channel Sevr | For each of 31 channels, 2-bit severity mask to consider data valid |
    | Packet Size | Watermark for batching events within one packet.  Set to 0 (no batching) |
    | Enable | Enable/disable streaming of BSSS |
    | UpdateBit | Set timestamp change (ns field bit 23..27) that limits new sample |
- Scalar data is transmitted from HPS ATCA carrier to CPU by UDP unicast
  on port 8197  
  - Packet format

    <table>
    <colgroup>
    <col style="width: 33%" />
    <col style="width: 33%" />
    <col style="width: 33%" />
    </colgroup>
    <tbody>
    <tr>
    <th>Field</th>
    <th>Size</th>
    <th>Description</th>
    </tr>
    &#10;<tr>
    <td>TimeStamp</td>
    <td>8B</td>
    <td>64-bit global timestamp from timing system</td>
    </tr>
    <tr>
    <td>PulseID</td>
    <td>8B</td>
    <td>64-bit pulse identifier</td>
    </tr>
    <tr>
    <td>ChannelMask</td>
    <td>4B</td>
    <td>Bit mask of channels to follow</td>
    </tr>
    <tr>
    <td>ServiceMask</td>
    <td>4B</td>
    <td>Bit mask of services to be updated with this packet (distinguishes
    BSSS/BLD)<br />
    SCS1H = bit0, SCSTH = bit1, SCSHH = bit2, SCH1H = bit3, and so on<br />
    BLD0 = bit16, BLD1 = bit17, ...</td>
    </tr>
    <tr>
    <td>ChannelData*</td>
    <td>4B*N</td>
    <td>Four bytes per channel.  N is equal to number of bits asserted in
    ChannelMask<br />
    Translation according to BSA driver definition</td>
    </tr>
    <tr>
    <td>ChannelValid</td>
    <td>4B</td>
    <td>Bit mask of channels that passed the Channel Sevr definition.  Same
    layout as ChannelMask.</td>
    </tr>
    </tbody>
    </table>

  - ChannelData is translated by CPU to floating point according to BSA
    driver definition

Features

- Global configuration management but local execution
  - Won't be immediately synchronous to configuration changes

Firmware Implementation

- Replicate BldAxiStream and Mux onto port 8197  
    

Software implementation

- Local IOC monitors global configuration PVs and hosts local
  configuration PVs
- Local packet processor separates BLD, BSSS and posts BSSS to EPICS
  thread, BLD in local thread

Also considered

- Create a streaming PV associated with each BSA definition
- Sub-sample BSA acquisitions in a synchronous way
  - First new entry each 100 ms
  - Global synchronization of subsampling accomplished by bit masks of
    timestamp  
    100 ms = ns \* 10\*\*8 = ns \* 1\<\<27 (128 ms) - make it
    configurable nth bit
  - Consequence is up to O(50) scalars streaming
    - Worst case metrics: 44\*8Hz+2\*(1Hz+10Hz+100Hz) = 574Hz packets  
                                      44\*128Hz+2\*() = 5.9kHz packets
      (worst case allowed by configurable parameters?)
    - Firmware maintains a mask of which defs have contributed in the
      current 128ms period
    - Some (so all) defs have their own update interval
      - Look for bit n\_(i=1,50) change in each timestamp

Effects on BSA

- No longer need to readout continuous acquisitions
  - Allow continuous acquisition setup to get streaming PV
  - User can still STOP acquisition and readout buffers
- Encouraging more continuous acquisitions could overload ATCA memory
  bus

 

 

 
