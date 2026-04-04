---
title: "XPM Issues"
confluence_page_id: "314550843"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=314550843"
version: 2
last_modified: "2021-07-01T09:36:49.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > XPM Issues"
---

Deadtime (~1.3%) from Opal/cmp011,cmp012 but not others.  Correlated
with low and variable message rate.  Low clock rate or message
corruption?  Same KCU firmware in Lab3 does not cause deadtime. 
Restoring the ClinkKcu1500Pgp2b firmware restores 0 deadtime and 20.6
MHz message rate.  Problem appears to be with ClinkKcu1500Pgp4 firmware.

Link message rates

<table class="wrapped">
<tbody>
<tr>
<th>Location</th>
<th>Device</th>
<th>Rate</th>
</tr>
&#10;<tr>
<td>LAB3:XPM:2</td>
<td>TDetSim</td>
<td>20635104+-1</td>
</tr>
<tr>
<td><br />
</td>
<td>Opal</td>
<td>20634980+-20</td>
</tr>
<tr>
<td>NEH:XPM:0</td>
<td>Opal/cmp005</td>
<td>20635137+-2</td>
</tr>
<tr>
<td><br />
</td>
<td>XPM:3</td>
<td>20635049+-2</td>
</tr>
<tr>
<td><br />
</td>
<td>XPM:2</td>
<td>20635061+-1</td>
</tr>
<tr>
<td><br />
</td>
<td>Opal/cmp011,12</td>
<td>20240000+-20000</td>
</tr>
<tr>
<td>NEH:XPM:2</td>
<td>XPM:4</td>
<td>20634822+-1</td>
</tr>
<tr>
<td><br />
</td>
<td>HSD 01.5e</td>
<td>20635074+-1</td>
</tr>
<tr>
<td><br />
</td>
<td>TDetSim/cmp001</td>
<td>20634943+-1</td>
</tr>
<tr>
<td><br />
</td>
<td>TDetSim/cmp001</td>
<td>20634906+-1</td>
</tr>
</tbody>
</table>
