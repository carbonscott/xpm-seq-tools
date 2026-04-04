---
title: "Simple Pattern Diagnostic (XPM)"
confluence_page_id: "473826107"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=473826107"
version: 3
last_modified: "2024-06-20T10:56:20.365-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Simple Pattern Diagnostic (XPM)"
---

When a readout group is configured, even if not enabled, it tracks
statistics on its event selection to allow for comparison with
expectations and other events in the system.  A useful interface for
using this is the *groupca* display in the LCLS2 DAQ, but everything is
available with EPICS PVA.

# Configuration

The event statistics are gathered as part of the readout group event
selection in the XPM.  So, *groupca* can be used to configure a readout
group in an XPM for this purpose.  In the case below, EventCode 270 is
monitored with Group 6.  Note that this may interfere with operation of
the DAQ, so configuration with *groupca* should only be done when the
DAQ is not otherwise being run.

  

# Statistics

The statistics are gathered in the XPM firmware and then retrieved at
1Hz to publish in EPICS PVA.  The monitoring gathers 4 statistics:

- First - the MHz bucket number for the first event after the 1H fixed
  rate marker
- Last - the MHz bucket number for the last event before the next 1H
  fixed rate marker
- MinIntv - the minimum interval between events
- MaxIntv - the maximum interval between events

plus the coincidence rates between each of the readout groups.

MHz bucket numbers (929kHz) are counted starting at 0 from the time of
the 1H fixed rate marker.  The full PV names are
DAQ:NEH:XPM:\*:PATT:GROUPS:{First,Last,MinIntv,MaxIntv} for the
statistics and DAQ:NEH:XPM:\*:PATT:Coinc for the array of coincidence
rates.

For the case below, Group 0 monitors EventCode 262, Group 6 monitors
EventCode 261, and Group 7 monitors the 71kHz fixed rate.  One can see
that both EventCode selections start at bucket 7 after the 1H marker,
because that is where beam is expected.  The Group 7 events are aligned
with the 1H marker, so the offset is 0.  Each of these event selections
have an equal value for the minimum and maximum intervals between
events.  This indicates they are simply periodic - they have a constant
interval between events for the entire 1 second monitoring.  For Group 0
(EventCode 262), an interval of 28 buckets is equivalent to a rate of
910,000/0.98/28 = 33163.3 Hz.  Similarly, Group1 is 910,000/0.98/280 = 
3316.3 Hz, and Group 7 is 910,000/0.98/13 = 71428.6 Hz.  The rates at
which each of these overlap with one another is given in the table that
follows.  Note that EventCodes 262 and 263 are perfectly overlapping,
which the 71kH fixed rate marker overlaps a deterministic but incomplete
fraction of the time.

  

A more relevant scenario is the case of bursting, where the beam does
not arrive with constant intervals but rather as trains of constant
intervals plus a constant gap between the trains, like in the picture
above.  In that case, the minimum interval will indicate the spacing
between bunches in the train, and the maximum interval will indicate
spacing between the trains.  Those numbers can be used to compare with
expectations to make sure they have the desired alignment and overlap.

  
