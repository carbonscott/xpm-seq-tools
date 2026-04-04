---
title: "Beam Synchronous Acquisition Service (BSAS)"
confluence_page_id: "341261208"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=341261208"
version: 1
last_modified: "2022-03-29T12:57:47.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Beam Synchronous Acquisition Service (BSAS)"
---

Yes, this sounds like all the other beam synchronous services.

The BSAS system is targeted at gathering scalar statistics from all
devices at a well-defined rate continuously for the purpose of serving
data to modeling programs utilizing machine learning.  It is derived
from the technology implemented for BLD and BSSS to push data from the
FPGA up to the CPU over UDP (enjoying the acronyms).  The data is then
published as EPICS NTTable records to be gathered by a collector service
and persisted to storage.

## Firmware Design

Application firmware asserts its scalar measurements onto the diagnostic
bus for consumption by the machine protection system and all of the beam
synchronous services contained within the timing system.  The BSAS
module configures three triggers to control acquisition of statistics
for the NTTable record: 

1.   A "table reset" trigger to indicate the beginning of data for a new
    NTTable record;
2.   A "row advance" trigger to indicate the beginning of a new row in
    the NTTable.  Upon receipt of this trigger, the FPGA transmits a UDP
    packet to the CPU containing the most recent row's statistics.
3.   An "acquire" trigger to indicate that the scalar measurements
    should be collected and added to the statistics for the current
    table row.

Trigger configurations use the same parameters as all trigger logic in
LCLS-II.  The triggers are expected to be configured to give the
following performance:

1.   The "table reset" trigger shall fire once a second to force an
    update of the NTTable record.
2.   The "row advance" trigger shall fire roughly no more often than
    once a millisecond.
3.   The "acquire" trigger may fire as often as desired to capture
    events of the proper category; e.g. beam going to a particular
    destination.

The BSAS module will respond to the triggers as follows:

1.   A "table reset" trigger forces the row counter to reset to zero. 
    If the firmware has been reset, then no acquisition begins until the
    first table reset trigger has been received.  A table reset trigger
    also has the effect of flushing (UDP packet) any currently
    accumulated row.  A table page counter is incremented with each
    table reset trigger and attached to all UDP headers to indicate
    whether a new table is being accumulated.
2.   A row advance trigger causes the current row's statistics, if any,
    to be flushed (via UDP).  If any statistics have been accumulated,
    the row counter is advanced.
3.   An acquire trigger causes the current scalars to be added to the
    statistics for the current row.  The first acquire trigger since (or
    coincident with) a row advance trigger causes the individual values
    of each scalar to be attached to the data that is sent up with each
    row's statistics.  The individual data samples allow the underlying
    distribution to be sampled.  The timestamp and pulseID of that
    sample are attached to the row data.  Scalar data is only added to
    the row statistics if its severity check passes the configured
    filter.  Individual sample data is always attached to the row, so
    downstream software will need to determine its quality by other
    means.

  
