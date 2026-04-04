---
title: "Epix in L2S-I DAQ"
confluence_page_id: "299928163"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=299928163"
version: 3
last_modified: "2020-11-27T19:19:33.000-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Epix in L2S-I DAQ"
---

## Overview

Epix detectors will appear in a variety of configurations : single
panels, "quad" detectors of 2x2 panels, "2M" detectors of  4 quads,
etc...  The various assemblies will have different sets of components
requiring configuration and monitoring.  On the other hand, the
calibration and analysis should be factorizable into separate panels
from which the larger assemblies are composed.

## EpixQuad

<table class="wrapped">
<tbody>
<tr>
<th>Description</th>
<th>Alg</th>
<th>DetType</th>
<th>DetName</th>
<th>Segment</th>
<th>Comments</th>
</tr>
&#10;<tr>
<td>Global configuration used to configure readout</td>
<td>config</td>
<td>epixquad</td>
<td>tmoEpixQuad</td>
<td>0</td>
<td>configDB storage/retrieval</td>
</tr>
<tr>
<td>Segment ("panel") configuration</td>
<td>config</td>
<td>epix</td>
<td>same</td>
<td>0..3</td>
<td><p>xtc contains:</p>
<p>trbit(4),</p>
<p>pixelConfigArray(4,178,192)</p>
<p>*seems like a problem to have two DetTypes for the same
DetName</p></td>
</tr>
<tr>
<td>Segment data</td>
<td>raw</td>
<td>epix</td>
<td>same</td>
<td>0..3</td>
<td><p>xtc contains:</p>
<p>raw(4,176,192), aux(4,2,192)</p></td>
</tr>
</tbody>
</table>

  
