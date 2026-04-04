---
title: "Destination Dependent Controls"
confluence_page_id: "573788087"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=573788087"
version: 3
last_modified: "2025-02-25T16:58:44.283-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Destination Dependent Controls"
---

## Register Addresses

The base address for the 8 engines is given below.

<table class="wrapped">
<tbody>
<tr>
<th scope="col">Engine</th>
<th scope="col">Control<br />
Sequence<br />
Bit Range</th>
<th scope="col">Mask<br />
Address</th>
<th scope="col">Mask<br />
Default</th>
<th scope="col">Interval<br />
Address<br />
Bit 0</th>
<th scope="col">Interval<br />
Default<br />
Bit 0</th>
<th scope="col">Interval<br />
Address<br />
Bit 1</th>
<th scope="col">Interval<br />
Default<br />
Bit 1</th>
<th scope="col">Interval<br />
Address<br />
Bit 2</th>
<th scope="col">Interval<br />
Default<br />
Bit 2</th>
<th scope="col">Interval<br />
Address<br />
Bit 3</th>
<th scope="col">Interval<br />
Default<br />
Bit 3</th>
</tr>
&#10;<tr>
<td><p>0</p></td>
<td>256-259</td>
<td>0xac000020</td>
<td>0x1</td>
<td>0xac000000</td>
<td>910,000 (1s)</td>
<td>0xac000008</td>
<td>91,000 (0.1s)</td>
<td>0xac000010</td>
<td>9,100 (0.01s)</td>
<td>0xac000018</td>
<td>910 (0.001s)</td>
</tr>
<tr>
<td>1</td>
<td>260-263</td>
<td>0xac001020</td>
<td>0x2</td>
<td>0xac001000</td>
<td>910,000</td>
<td>0xac001008</td>
<td>91,000</td>
<td>0xac001010</td>
<td>9,100</td>
<td>0xac001018</td>
<td>910</td>
</tr>
<tr>
<td>2</td>
<td>264-267</td>
<td>0xac002020</td>
<td>0x4</td>
<td>0xac002000</td>
<td>910,000</td>
<td>0xac002008</td>
<td>91,000</td>
<td>0xac002010</td>
<td>9,100</td>
<td>0xac002018</td>
<td>910</td>
</tr>
<tr>
<td>3</td>
<td>268-271</td>
<td>0xac003020</td>
<td>0x8</td>
<td>0xac003000</td>
<td>910,000</td>
<td>0xac003008</td>
<td>91,000</td>
<td>0xac003010</td>
<td>9,100</td>
<td>0xac003018</td>
<td>910</td>
</tr>
<tr>
<td>4</td>
<td>272-275</td>
<td>0xac004020</td>
<td>0x10</td>
<td>0xac004000</td>
<td>910,000</td>
<td>0xac004008</td>
<td>91,000</td>
<td>0xac004010</td>
<td>9,100</td>
<td>0xac004018</td>
<td>910</td>
</tr>
<tr>
<td>5</td>
<td>276-279</td>
<td>0xac005020</td>
<td>0x20</td>
<td>0xac005000</td>
<td>910,000</td>
<td>0xac005008</td>
<td>91,000</td>
<td>0xac005010</td>
<td>9,100</td>
<td>0xac005018</td>
<td>910</td>
</tr>
<tr>
<td>6</td>
<td>280-283</td>
<td>0xac006020</td>
<td>0x40</td>
<td>0xac006000</td>
<td>910,000</td>
<td>0xac006008</td>
<td>91,000</td>
<td>0xac006010</td>
<td>9,100</td>
<td>0xac006018</td>
<td>910</td>
</tr>
<tr>
<td>7</td>
<td>284-287</td>
<td>0xac007020</td>
<td>0x80</td>
<td>0xac007000</td>
<td>910,000</td>
<td>0xac007008</td>
<td>91,000</td>
<td>0xac007010</td>
<td>9,100</td>
<td>0xac007018</td>
<td>910</td>
</tr>
</tbody>
</table>

## Configuration by standalone tools

> regtst -a 10.0.1.102 -r 0xac006020,0xfc  (changes engine 6 to fire on any of destinations 2 to 7)
>     regtst -a 10.0.1.102 -r 0xac006018,91    (changes engine 6 bit 3 to fire at intervals as small as 91 (0.1ms))
