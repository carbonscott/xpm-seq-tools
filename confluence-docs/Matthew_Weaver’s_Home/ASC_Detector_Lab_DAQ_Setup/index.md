---
title: "ASC Detector Lab DAQ Setup"
confluence_page_id: "337054774"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=337054774"
version: 2
last_modified: "2022-11-15T10:32:23.000-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > ASC Detector Lab DAQ Setup"
---

DRP Nodes

<table class="wrapped">
<tbody>
<tr>
<th>Node</th>
<th>KCU Firmware</th>
<th>Lane Assignments</th>
</tr>
&#10;<tr>
<td>drp-det-cmp001</td>
<td>DrpTDet (datadev_0)</td>
<td><br />
</td>
</tr>
<tr>
<td>drp-det-cmp002</td>
<td>Lcls2EpixHrXilinxKcu1500Pgp4_6Gbps</td>
<td><br />
</td>
</tr>
</tbody>
</table>

  

<span style="letter-spacing: 0.0px;">DAQ Setup</span>

<span style="letter-spacing: 0.0px;">~detopr/daq/det.cnf</span>

<span style="letter-spacing: 0.0px;">Segment levels are:</span>

<table class="wrapped">
<tbody>
<tr>
<th>Type</th>
<th>drp -D &lt;arg&gt;</th>
<th>Notes</th>
</tr>
&#10;<tr>
<td>Timing</td>
<td>tb</td>
<td>Lcls2EpixHR or cameralink_gateway or .. KCU image</td>
</tr>
<tr>
<td>EpixHR2x2</td>
<td>epixhr2x2</td>
<td><br />
</td>
</tr>
<tr>
<td>Wave8/FIM</td>
<td>wave8</td>
<td><br />
</td>
</tr>
</tbody>
</table>

  

<span style="letter-spacing: 0.0px;">Running the DAQ  </span>

> ssh detopr@drp-ued-cmp001  
> cd daq  
> source setup_env.sh  
> ./restart_daq.sh  
>   
> ./stop_daq.sh

aaa

  
