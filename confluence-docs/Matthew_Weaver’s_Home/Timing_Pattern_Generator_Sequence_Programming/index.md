---
title: "Timing Pattern Generator Sequence Programming"
confluence_page_id: "343730216"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=343730216"
version: 7
last_modified: "2025-03-26T12:29:47.663-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Timing Pattern Generator Sequence Programming"
---

The Timing Pattern Generator (TPG) has several sequence engines whose
function is to indicate the timing buckets (929kHz intervals) upon
which:

- beam requests are *allowed*  on a particular beam line,
- beam is currently requested on a particular beam line, and
- which of the 288 control bits / trigger inputs are active.

A sequence engine is a small processing unit that is programmed with an
instruction set consisting of synchronization instructions, control
request instructions, and branch instructions.  Each engine has its own
instruction cache implemented in the FPGA for guaranteed in-time
access.  The instruction cache is sized for 2048 instructions, so
several instructions sets may be programmed in addition to the one
currently executing.  Programming of the engines is performed via EPICS
channel access.  A python implementation has been created to make
programming easier.

### Sequence Engine Instructions

<table class="wrapped">
<tbody>
<tr>
<th>Instruction Name</th>
<th>Arg0</th>
<th>Arg1</th>
<th>Arg2</th>
<th>Description</th>
</tr>
&#10;<tr>
<td>FixedRateSync</td>
<td>marker, 10b</td>
<td>occurrence, 12b</td>
<td><br />
</td>
<td>Wait for N occurrences of fixed rate marker. <br />
Because the occurrence argument is limited to 12 bits, it may not be
given values &gt; 4095. <br />
Longer delays may be achieved by using multiple instruction and/or using
the conditional branch instruction.</td>
</tr>
<tr>
<td>ACRateSync</td>
<td>timeslot mask, 6b</td>
<td>marker, 10b</td>
<td>occurrence, 12b</td>
<td>Wait for N occurrences of AC rate marker with timeslot in mask</td>
</tr>
<tr>
<td>BeamRequest</td>
<td>charge (pC), 16b</td>
<td><br />
</td>
<td><br />
</td>
<td>Assert a request for beam with charge value.  Note that the charge
value may be overridden by other TPG functions.</td>
</tr>
<tr>
<td>ControlRequest</td>
<td>output mask, 4b</td>
<td><br />
</td>
<td><br />
</td>
<td>Assert a request for control bits equal to output mask.</td>
</tr>
<tr>
<td>Branch Unconditional</td>
<td>target instruction, 11b</td>
<td><br />
</td>
<td><br />
</td>
<td>Branch back to target instruction unconditionally.</td>
</tr>
<tr>
<td>Branch Conditional</td>
<td>target instruction, 11b</td>
<td>counter, 2b</td>
<td>counter value, 12b</td>
<td>Branch back to target instruction until conditional counter reaches
its target value.  Conditional counter resets to 0 after reaching target
value (or on engine reset).</td>
</tr>
<tr>
<td>Wait*</td>
<td>marker</td>
<td>occurrence</td>
<td><br />
</td>
<td>A macro to encapsulate the FixedRateSync instruction, especially
when occurrence exceeds the 12-bit limit.  The macro will be substituted
at load time into the necessary set of <em>FixedRateSync</em> and
<em>Branch Conditional</em> instructions to achieve the requested
delay.  (Currently, only available in the XPM software stack)</td>
</tr>
<tr>
<td>WaitA*</td>
<td>timeslot mask</td>
<td>marker</td>
<td>occurrence</td>
<td>A macro analogous to <em>Wait</em> using <em>ACRateSync</em>. 
(Currently, only available in the XPM software stack)</td>
</tr>
</tbody>
</table>

  

### Timing Frame Result

In a given 929kHz timing bucket, the allow engine outputs determine
which beam engines are eligible for scheduling beam.  The *allowed* 
beam engines then forward their requests to the priority arbitration
unit with the destination assignment for that beam engine.  Priority
arbitration resolves multiple engine requests for the same timing
bucket, where each beam engine is assigned its own relative priority. 
The final result makes up the beam request word in the timing frame
which indicates the beam destination, if any, and the assigned charge
(which may be overridden in downstream logic).

In addition, each of the control engines directly maps their output into
bits in the timing frame.  Currently, the TPG implements 68 control
engines, each with 4 bits of output.  Those outputs map to the first 272
bits of control bits in the timing frame - bits 0 thru 3 of the first
engine map to timing frame control bits 0 thru 3, bits 0 thru 3 of the
second engine map to timing frame controls bits 4 thru 7, and so on. 
The final 16 control bits are currently left at 0, since it is
anticipated they will be overwritten by the individual experiment hutch
timing system masters.

### Python Implementation

The lcls2-timing-patterns repo on slaclab github
([github.com:slaclab/lcls2-timing-patterns.git](https://confluence.slac.stanford.edu/github.com:slaclab/lcls2-timing-patterns.git))
contains a python implementation for programming the TPG sequence
engines.  Python class representations for each of the programmer
instructions are found in tools/seq.py.  The SeqUser python class (found
in tools/seqprogram.py) implements the interface that accepts a list of
python instruction objects and loads the instruction set into the
targeted sequence engine.

Example code looks like this: (test_data/AC180.py)

> from psdaq.seq.seq import *
>
>     sync_marker = 4  # 1Hz AC
>         
>     instrset = []
>     #  Insert global sync instruction for timeslot 1
>     instrset.append(ACRateSync(timeslotm=(1<<0),marker=sync_marker,occ=1))
>
>     instrset.append(ControlRequest(1))
>     instrset.append(ACRateSync(timeslotm=(1<<0)|(1<<2)|(1<<4),marker=0,occ=1))
>     instrset.append(Branch.unconditional(line=1))
>
>     descset = ['180Hz']
>
>     title = 'AC180'

Programming into the TPG could be done by:

> \[weaver@lcls-dev3 lcls2-timing-patterns\]\$ python
> tools/seqprogram.py --help  
> main  
> usage: seqprogram.py \[-h\] seq pv
>
> sequence pva programming
>
> positional arguments:  
>   seq         sequence script  
>   pv          sequence engine pv; e.g. XPM:0:SEQENG:0
>
> optional arguments:  
>   -h, --help  show this help message and exit
>
> python tools/seqprogram.py test_data/AC180.py
> TPG:SYS0<span style="color:var(--ds-text-accent-blue-bolder,#09326c);">:SEQENG:0</span>

### Higher Level Support

An early presentation can be found here
(<https://docs.google.com/presentation/d/1U8KMvqXQfYE0Llfa8rDU_usR019NMHJofbFtllAxTms/edit?usp=sharing>).

Within the lcls2-timing-patterns repository
([github.com:slaclab/lcls2-timing-patterns.git](https://confluence.slac.stanford.edu/github.com:slaclab/lcls2-timing-patterns.git))
are python tools to support the generation, simulation, viewing, and
programming of sets of sequences for creating the larger timing pattern.

#### Generation

The set of instructions for the sequence engines are each represented by
a python class found in *tools/seq.py*.  Those classes encapsulate the
behavior of the instructions used during simulation and the encoding of
the instructions used for programming.

Two classes \\ *PeriodicGenerator* and *TrainGenerator* \\ assist in
generating instruction sets for parametrizable scenarios. The
*seq_lookup.py* methods contain sets of prepared instructions for reuse
by name.

For the TPG, scripts which generate all the instructions sets for modes
available to the operators are located in the *lcls* sub-directory.  

  

  

  
