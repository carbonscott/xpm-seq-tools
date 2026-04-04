---
title: "LCLS-2 Timing Pattern Generation Principles"
confluence_page_id: "388825472"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=388825472"
version: 18
last_modified: "2024-03-05T06:36:06.894-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > LCLS-2 Timing Pattern Generation Principles"
---

# 

# The "1Hz" repetition interval

A lowest rate repetition interval convention was chosen.  This allows

1.   Exact statistics to be calculated for the known interval
2.   A conventional time to synchronize external events or sequences

Because the base machine rate is 13/14 MHz, a fractional number of beam
buckets (928,571-3/7) is produced in one second.  Thus, one second
cannot be the repetition interval.  The interval of 0.98 seconds was
chosen, because exactly 910,000 beam buckets appear in that interval. 
The value 910,000 has many integer factors to allow for sub-harmonic
rates all repeating in the 0.98 second interval.

910,000 = 2<sup>4</sup> x 5<sup>4</sup> x 7 x 13 = 100 different
combinations or 100 distinct sub-harmonics.  The full set of fixed
period bunch rates is tabulated below.

<table class="wrapped">
<tbody>
<tr>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
</tr>
<tr>
<td>928571</td>
<td>1</td>
<td>()</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13265</td>
<td>70</td>
<td>(2, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2040</td>
<td>455</td>
<td>(5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>408</td>
<td>2275</td>
<td>(5, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>66</td>
<td>14000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 7)</td>
</tr>
<tr>
<td>464285</td>
<td>2</td>
<td>(2)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>11607</td>
<td>80</td>
<td>(2, 2, 2, 2, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1857</td>
<td>500</td>
<td>(2, 2, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>371</td>
<td>2500</td>
<td>(2, 2, 5, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>57</td>
<td>16250</td>
<td>(2, 5, 5, 5, 5, 13)</td>
</tr>
<tr>
<td>232142</td>
<td>4</td>
<td>(2, 2)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10204</td>
<td>91</td>
<td>(7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1785</td>
<td>520</td>
<td>(2, 2, 2, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>357</td>
<td>2600</td>
<td>(2, 2, 2, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>53</td>
<td>17500</td>
<td>(2, 2, 5, 5, 5, 5, 7)</td>
</tr>
<tr>
<td>185714</td>
<td>5</td>
<td>(5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>9285</td>
<td>100</td>
<td>(2, 2, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1658</td>
<td>560</td>
<td>(2, 2, 2, 2, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>331</td>
<td>2800</td>
<td>(2, 2, 2, 2, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>51</td>
<td>18200</td>
<td>(2, 2, 2, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>132653</td>
<td>7</td>
<td>(7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8928</td>
<td>104</td>
<td>(2, 2, 2, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1485</td>
<td>625</td>
<td>(5, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>285</td>
<td>3250</td>
<td>(2, 5, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>40</td>
<td>22750</td>
<td>(2, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>116071</td>
<td>8</td>
<td>(2, 2, 2)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8290</td>
<td>112</td>
<td>(2, 2, 2, 2, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1428</td>
<td>650</td>
<td>(2, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>265</td>
<td>3500</td>
<td>(2, 2, 5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>35</td>
<td>26000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 13)</td>
</tr>
<tr>
<td>92857</td>
<td>10</td>
<td>(2, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7428</td>
<td>125</td>
<td>(5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1326</td>
<td>700</td>
<td>(2, 2, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>255</td>
<td>3640</td>
<td>(2, 2, 2, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>28</td>
<td>32500</td>
<td>(2, 2, 5, 5, 5, 5, 13)</td>
</tr>
<tr>
<td>71428</td>
<td>13</td>
<td>(13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7142</td>
<td>130</td>
<td>(2, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1275</td>
<td>728</td>
<td>(2, 2, 2, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>212</td>
<td>4375</td>
<td>(5, 5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>26</td>
<td>35000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 7)</td>
</tr>
<tr>
<td>66326</td>
<td>14</td>
<td>(2, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>6632</td>
<td>140</td>
<td>(2, 2, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1061</td>
<td>875</td>
<td>(5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>204</td>
<td>4550</td>
<td>(2, 5, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>25</td>
<td>36400</td>
<td>(2, 2, 2, 2, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>58035</td>
<td>16</td>
<td>(2, 2, 2, 2)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5306</td>
<td>175</td>
<td>(5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1020</td>
<td>910</td>
<td>(2, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>185</td>
<td>5000</td>
<td>(2, 2, 2, 5, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>20</td>
<td>45500</td>
<td>(2, 2, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>46428</td>
<td>20</td>
<td>(2, 2, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5102</td>
<td>182</td>
<td>(2, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>928</td>
<td>1000</td>
<td>(2, 2, 2, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>178</td>
<td>5200</td>
<td>(2, 2, 2, 2, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>16</td>
<td>56875</td>
<td>(5, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>37142</td>
<td>25</td>
<td>(5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4642</td>
<td>200</td>
<td>(2, 2, 2, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>892</td>
<td>1040</td>
<td>(2, 2, 2, 2, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>142</td>
<td>6500</td>
<td>(2, 2, 5, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>14</td>
<td>65000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 13)</td>
</tr>
<tr>
<td>35714</td>
<td>26</td>
<td>(2, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4464</td>
<td>208</td>
<td>(2, 2, 2, 2, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>742</td>
<td>1250</td>
<td>(2, 5, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>132</td>
<td>7000</td>
<td>(2, 2, 2, 5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13</td>
<td>70000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 7)</td>
</tr>
<tr>
<td>33163</td>
<td>28</td>
<td>(2, 2, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3714</td>
<td>250</td>
<td>(2, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>714</td>
<td>1300</td>
<td>(2, 2, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>127</td>
<td>7280</td>
<td>(2, 2, 2, 2, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10</td>
<td>91000</td>
<td>(2, 2, 2, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>26530</td>
<td>35</td>
<td>(5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3571</td>
<td>260</td>
<td>(2, 2, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>663</td>
<td>1400</td>
<td>(2, 2, 2, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>114</td>
<td>8125</td>
<td>(5, 5, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8</td>
<td>113750</td>
<td>(2, 5, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>23214</td>
<td>40</td>
<td>(2, 2, 2, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3316</td>
<td>280</td>
<td>(2, 2, 2, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>637</td>
<td>1456</td>
<td>(2, 2, 2, 2, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>106</td>
<td>8750</td>
<td>(2, 5, 5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7</td>
<td>130000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 13)</td>
</tr>
<tr>
<td>18571</td>
<td>50</td>
<td>(2, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2857</td>
<td>325</td>
<td>(5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>571</td>
<td>1625</td>
<td>(5, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>102</td>
<td>9100</td>
<td>(2, 2, 5, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5</td>
<td>182000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>17857</td>
<td>52</td>
<td>(2, 2, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2653</td>
<td>350</td>
<td>(2, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>530</td>
<td>1750</td>
<td>(2, 5, 5, 5, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>92</td>
<td>10000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4</td>
<td>227500</td>
<td>(2, 2, 5, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>16581</td>
<td>56</td>
<td>(2, 2, 2, 7)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2551</td>
<td>364</td>
<td>(2, 2, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>510</td>
<td>1820</td>
<td>(2, 2, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>81</td>
<td>11375</td>
<td>(5, 5, 5, 7, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2</td>
<td>455000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 7, 13)</td>
</tr>
<tr>
<td>14285</td>
<td>65</td>
<td>(5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2321</td>
<td>400</td>
<td>(2, 2, 2, 2, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>464</td>
<td>2000</td>
<td>(2, 2, 2, 2, 5, 5, 5)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>71</td>
<td>13000</td>
<td>(2, 2, 2, 5, 5, 5, 13)</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1</td>
<td>910000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 7, 13)</td>
</tr>
</tbody>
</table>

## Fixed Rate Marker Coincidences

One way of sub-sampling a fixed interval rate is to require coincidence
with a slower fixed rate marker.  For example, sub-sampling 33 kHz beam
by requiring coincidence with the 10 Hz fixed rate marker will yield 10
Hz of triggers in-time with the beam.  This is not always the case when
the intervals do not share common factors.  Below is a table indicating
the overlap of several fixed interval periods with the set of fixed rate
markers.

<table class="wrapped" style="width:100%;">
<colgroup>
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
</colgroup>
<tbody>
<tr>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : ">rate, Hz</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 71kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 100H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : ">rate, Hz</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 71kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 100H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : ">rate, Hz</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 71kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 100H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : ">rate, Hz</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 71kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1kH</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 100H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 10H</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "> 1H</td>
</tr>
<tr>
<td>928571</td>
<td>71428</td>
<td>10204</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8290</td>
<td>637</td>
<td>637</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>928</td>
<td>71</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>106</td>
<td>8</td>
<td>8</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>464285</td>
<td>35714</td>
<td>5102</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7428</td>
<td>571</td>
<td>81</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>892</td>
<td>892</td>
<td>127</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>232142</td>
<td>17857</td>
<td>2551</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7142</td>
<td>7142</td>
<td>1020</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>742</td>
<td>57</td>
<td>8</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>92</td>
<td>7</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
</tr>
<tr>
<td>185714</td>
<td>14285</td>
<td>2040</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>6632</td>
<td>510</td>
<td>510</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>714</td>
<td>714</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>81</td>
<td>81</td>
<td>81</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>132653</td>
<td>10204</td>
<td>10204</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5306</td>
<td>408</td>
<td>408</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>663</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>71</td>
<td>71</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>116071</td>
<td>8928</td>
<td>1275</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5102</td>
<td>5102</td>
<td>5102</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>637</td>
<td>637</td>
<td>637</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>66</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>1</td>
</tr>
<tr>
<td>92857</td>
<td>7142</td>
<td>1020</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4642</td>
<td>357</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>571</td>
<td>571</td>
<td>81</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>57</td>
<td>57</td>
<td>8</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>71428</td>
<td>71428</td>
<td>10204</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4464</td>
<td>4464</td>
<td>637</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>530</td>
<td>40</td>
<td>40</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>53</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>66326</td>
<td>5102</td>
<td>5102</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3714</td>
<td>285</td>
<td>40</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>510</td>
<td>510</td>
<td>510</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>58035</td>
<td>4464</td>
<td>637</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3571</td>
<td>3571</td>
<td>510</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>464</td>
<td>35</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>40</td>
<td>40</td>
<td>40</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>46428</td>
<td>3571</td>
<td>510</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3316</td>
<td>255</td>
<td>255</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>408</td>
<td>408</td>
<td>408</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>35</td>
<td>35</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>1</td>
</tr>
<tr>
<td>37142</td>
<td>2857</td>
<td>408</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2857</td>
<td>2857</td>
<td>408</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>371</td>
<td>28</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>28</td>
<td>28</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>35714</td>
<td>35714</td>
<td>5102</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2653</td>
<td>204</td>
<td>204</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>357</td>
<td>357</td>
<td>51</td>
<td>51</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>26</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>33163</td>
<td>2551</td>
<td>2551</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2551</td>
<td>2551</td>
<td>2551</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>331</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>5</td>
<td>1</td>
</tr>
<tr>
<td>26530</td>
<td>2040</td>
<td>2040</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2321</td>
<td>178</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>285</td>
<td>285</td>
<td>40</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>23214</td>
<td>1785</td>
<td>255</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2040</td>
<td>2040</td>
<td>2040</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>265</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>16</td>
<td>16</td>
<td>16</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>18571</td>
<td>1428</td>
<td>204</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1857</td>
<td>142</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>255</td>
<td>255</td>
<td>255</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>14</td>
<td>14</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>17857</td>
<td>17857</td>
<td>2551</td>
<td>510</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1785</td>
<td>1785</td>
<td>255</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>212</td>
<td>16</td>
<td>16</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
</tr>
<tr>
<td>16581</td>
<td>1275</td>
<td>1275</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1658</td>
<td>127</td>
<td>127</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>204</td>
<td>204</td>
<td>204</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>1</td>
</tr>
<tr>
<td>14285</td>
<td>14285</td>
<td>2040</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1485</td>
<td>114</td>
<td>16</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>185</td>
<td>14</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8</td>
<td>8</td>
<td>8</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>13265</td>
<td>1020</td>
<td>1020</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1428</td>
<td>1428</td>
<td>204</td>
<td>204</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>178</td>
<td>178</td>
<td>25</td>
<td>25</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7</td>
<td>7</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
</tr>
<tr>
<td>11607</td>
<td>892</td>
<td>127</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1326</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>142</td>
<td>142</td>
<td>20</td>
<td>20</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>5</td>
<td>1</td>
</tr>
<tr>
<td>10204</td>
<td>10204</td>
<td>10204</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1275</td>
<td>1275</td>
<td>1275</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>132</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>4</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>9285</td>
<td>714</td>
<td>102</td>
<td>102</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1061</td>
<td>81</td>
<td>81</td>
<td>40</td>
<td>20</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>127</td>
<td>127</td>
<td>127</td>
<td>127</td>
<td>25</td>
<td>5</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>2</td>
<td>1</td>
</tr>
<tr>
<td>8928</td>
<td>8928</td>
<td>1275</td>
<td>255</td>
<td>51</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1020</td>
<td>1020</td>
<td>1020</td>
<td>1020</td>
<td>102</td>
<td>10</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>114</td>
<td>114</td>
<td>16</td>
<td>8</td>
<td>4</td>
<td>2</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
<td>1</td>
</tr>
</tbody>
</table>

# Synchronizing externally generated sequences

# Sequence engine constraints

The sequence engines are small processors that have 6 instructions:

1.   Wait for N fixed rate markers of type M
    1.   N is 12-bit range
2.   Wait for N AC rate markers of type M and in timeslots S
    1.   N is 12-bit range
3.   Request beam or event codes
4.   Branch to another instruction unconditionally
5.   Branch to another instruction conditional upon a counter
    1.  4 counters are available per engine
    2.  counter range is 12 bits
6.   Signal software

# Multiple Fixed Rate Destinations

Many considerations arise when scheduling beam to multiple
destinations.  Among these are:

1.  Must the beam generated from the injector be with fixed spacing, or
    can it have arbitrary spacing
2.  Must the beam down the LINAC (before or after DIAG0) have fixed
    spacing, or can it have arbitrary spacing
3.  Can one destination steal beam that was intended for another, or
    must rates to both destinations be unmodified.
4.  more...

The case of requiring a minimum rate of beam to the DUMPBSY or to DIAG0
while delivering to an undulator line is a multiple destination case.

## Staggering

A strategy for generating beam to two destinations with no overlap
("stealing") is to stagger them so they are known to never overlap.  If
each destination requires beam with fixed spacing, then those spacings
must have a common factor to guarantee they will never overlap.  For
example, if we are generating 33 kHz (spacing = 28) to one destination
and 26.5 kHz (spacing = 35) to another destination, they can be
staggered.  The reason is that 28 (2 x 2 x 7) and 24 (5 x 7) have a
common factor (7).  Thus, there are 7 phases or stagger offsets that can
be chosen, and these rates will remain on their phase/offset never
coinciding.  The situation before staggering is illustrated below with
the 26.5 kHz bunch rate above and the 33 kHz bunch rate below.

The horizontal grid spacing of 7 shows how the two bunch spacings share
a common factor of 7; they always occur on the gridline.  Thus, one can
be staggered with respect to the other in the space between the
gridlines, and they will never overlap.  The mark at bucket 140 is the
least common multiple of the bunch spacings; thus the pattern repeats
every 140 buckets, and we needn't look any further.

The following table shows all the fixed rates and whether they can
stagger in 2, 4, 5, 7, 8, 10, or 13 offsets; there is no reason to stop
at 13 except for table space here.  Any fixed rates which must be
generated together, should all belong to the same staggering group where
the stagger factor is greater than or equal  to the number of
simultaneous rates.

<table class="relative-table wrapped" style="width: 189.539%;">
<colgroup>
<col style="width: 3%" />
<col style="width: 2%" />
<col style="width: 2%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 2%" />
<col style="width: 2%" />
<col style="width: 3%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 2%" />
<col style="width: 2%" />
<col style="width: 3%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 2%" />
<col style="width: 2%" />
<col style="width: 4%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 2%" />
<col style="width: 3%" />
<col style="width: 4%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
<col style="width: 1%" />
</colgroup>
<tbody>
<tr>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td colspan="7">stagger group</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td colspan="7">stagger group</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td colspan="7">stagger group</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td colspan="7">stagger group</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td colspan="7">stagger group</td>
</tr>
<tr>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td>2</td>
<td>4</td>
<td>5</td>
<td>7</td>
<td>8</td>
<td>10</td>
<td>13</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td>2</td>
<td>4</td>
<td>5</td>
<td>7</td>
<td>8</td>
<td>10</td>
<td>13</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td>2</td>
<td>4</td>
<td>5</td>
<td>7</td>
<td>8</td>
<td>10</td>
<td>13</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td>2</td>
<td>4</td>
<td>5</td>
<td>7</td>
<td>8</td>
<td>10</td>
<td>13</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>rate, Hz</td>
<td>spacing</td>
<td>factors</td>
<td>2</td>
<td>4</td>
<td>5</td>
<td>7</td>
<td>8</td>
<td>10</td>
<td>13</td>
</tr>
<tr>
<td>928571</td>
<td>1</td>
<td>()</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13265</td>
<td>70</td>
<td>(2, 5, 7)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2040</td>
<td>455</td>
<td>(5, 7, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>408</td>
<td>2275</td>
<td>(5, 5, 7, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>66</td>
<td>14000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
</tr>
<tr>
<td>464285</td>
<td>2</td>
<td>(2,)</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>11607</td>
<td>80</td>
<td>(2, 2, 2, 2, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1857</td>
<td>500</td>
<td>(2, 2, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>371</td>
<td>2500</td>
<td>(2, 2, 5, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>57</td>
<td>16250</td>
<td>(2, 5, 5, 5, 5, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>232142</td>
<td>4</td>
<td>(2, 2)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10204</td>
<td>91</td>
<td>(7, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1785</td>
<td>520</td>
<td>(2, 2, 2, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>357</td>
<td>2600</td>
<td>(2, 2, 2, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>53</td>
<td>17500</td>
<td>(2, 2, 5, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
</tr>
<tr>
<td>185714</td>
<td>5</td>
<td>(5,)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>9285</td>
<td>100</td>
<td>(2, 2, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1658</td>
<td>560</td>
<td>(2, 2, 2, 2, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>331</td>
<td>2800</td>
<td>(2, 2, 2, 2, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>51</td>
<td>18200</td>
<td>(2, 2, 2, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>132653</td>
<td>7</td>
<td>(7,)</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8928</td>
<td>104</td>
<td>(2, 2, 2, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1485</td>
<td>625</td>
<td>(5, 5, 5, 5)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>285</td>
<td>3250</td>
<td>(2, 5, 5, 5, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>40</td>
<td>22750</td>
<td>(2, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>116071</td>
<td>8</td>
<td>(2, 2, 2)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8290</td>
<td>112</td>
<td>(2, 2, 2, 2, 7)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1428</td>
<td>650</td>
<td>(2, 5, 5, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>265</td>
<td>3500</td>
<td>(2, 2, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>35</td>
<td>26000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>92857</td>
<td>10</td>
<td>(2, 5)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7428</td>
<td>125</td>
<td>(5, 5, 5)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1326</td>
<td>700</td>
<td>(2, 2, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>255</td>
<td>3640</td>
<td>(2, 2, 2, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>28</td>
<td>32500</td>
<td>(2, 2, 5, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>71428</td>
<td>13</td>
<td>(13,)</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7142</td>
<td>130</td>
<td>(2, 5, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1275</td>
<td>728</td>
<td>(2, 2, 2, 7, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>212</td>
<td>4375</td>
<td>(5, 5, 5, 5, 7)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>26</td>
<td>35000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
</tr>
<tr>
<td>66326</td>
<td>14</td>
<td>(2, 7)</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>6632</td>
<td>140</td>
<td>(2, 2, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1061</td>
<td>875</td>
<td>(5, 5, 5, 7)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>204</td>
<td>4550</td>
<td>(2, 5, 5, 7, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>25</td>
<td>36400</td>
<td>(2, 2, 2, 2, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>58035</td>
<td>16</td>
<td>(2, 2, 2, 2)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5306</td>
<td>175</td>
<td>(5, 5, 7)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1020</td>
<td>910</td>
<td>(2, 5, 7, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>185</td>
<td>5000</td>
<td>(2, 2, 2, 5, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>20</td>
<td>45500</td>
<td>(2, 2, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>46428</td>
<td>20</td>
<td>(2, 2, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5102</td>
<td>182</td>
<td>(2, 7, 13)</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>928</td>
<td>1000</td>
<td>(2, 2, 2, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>178</td>
<td>5200</td>
<td>(2, 2, 2, 2, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>16</td>
<td>56875</td>
<td>(5, 5, 5, 5, 7, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
</tr>
<tr>
<td>37142</td>
<td>25</td>
<td>(5, 5)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4642</td>
<td>200</td>
<td>(2, 2, 2, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>892</td>
<td>1040</td>
<td>(2, 2, 2, 2, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>142</td>
<td>6500</td>
<td>(2, 2, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>14</td>
<td>65000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>35714</td>
<td>26</td>
<td>(2, 13)</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4464</td>
<td>208</td>
<td>(2, 2, 2, 2, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>742</td>
<td>1250</td>
<td>(2, 5, 5, 5, 5)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>132</td>
<td>7000</td>
<td>(2, 2, 2, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13</td>
<td>70000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
</tr>
<tr>
<td>33163</td>
<td>28</td>
<td>(2, 2, 7)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3714</td>
<td>250</td>
<td>(2, 5, 5, 5)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>714</td>
<td>1300</td>
<td>(2, 2, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>127</td>
<td>7280</td>
<td>(2, 2, 2, 2, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10</td>
<td>91000</td>
<td>(2, 2, 2, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>26530</td>
<td>35</td>
<td>(5, 7)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3571</td>
<td>260</td>
<td>(2, 2, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>663</td>
<td>1400</td>
<td>(2, 2, 2, 5, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>114</td>
<td>8125</td>
<td>(5, 5, 5, 5, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8</td>
<td>113750</td>
<td>(2, 5, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>23214</td>
<td>40</td>
<td>(2, 2, 2, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3316</td>
<td>280</td>
<td>(2, 2, 2, 5, 7)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>637</td>
<td>1456</td>
<td>(2, 2, 2, 2, 7, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>106</td>
<td>8750</td>
<td>(2, 5, 5, 5, 5, 7)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7</td>
<td>130000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>18571</td>
<td>50</td>
<td>(2, 5, 5)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2857</td>
<td>325</td>
<td>(5, 5, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>571</td>
<td>1625</td>
<td>(5, 5, 5, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>102</td>
<td>9100</td>
<td>(2, 2, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5</td>
<td>182000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>17857</td>
<td>52</td>
<td>(2, 2, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2653</td>
<td>350</td>
<td>(2, 5, 5, 7)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>530</td>
<td>1750</td>
<td>(2, 5, 5, 5, 7)</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>92</td>
<td>10000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4</td>
<td>227500</td>
<td>(2, 2, 5, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>16581</td>
<td>56</td>
<td>(2, 2, 2, 7)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2551</td>
<td>364</td>
<td>(2, 2, 7, 13)</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>510</td>
<td>1820</td>
<td>(2, 2, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>81</td>
<td>11375</td>
<td>(5, 5, 5, 7, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2</td>
<td>455000</td>
<td>(2, 2, 2, 5, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
<tr>
<td>14285</td>
<td>65</td>
<td>(5, 13)</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td><br />
</td>
<td><br />
</td>
<td><br />
</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2321</td>
<td>400</td>
<td>(2, 2, 2, 2, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>464</td>
<td>2000</td>
<td>(2, 2, 2, 2, 5, 5, 5)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>71</td>
<td>13000</td>
<td>(2, 2, 2, 5, 5, 5, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td><br />
</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1</td>
<td>910000</td>
<td>(2, 2, 2, 2, 5, 5, 5, 5, 7, 13)</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
<td>x</td>
</tr>
</tbody>
</table>

## Fixed Spacing in the LINAC

If we require that beam down the LINAC have a fixed spacing until it
reaches the spreader kicker, and the beam to each undulator line after
the spreader kicker has its own fixed spacing, then the LINAC beam
spacing must be chosen to be a common factor of the spacings for each of
the undulator lines. 

For the 33 kHz (spacing = 28) and 10 kHz (spacing = 91) example, the
common factor is 7 (or 1).  So, the bunch spacing down the LINAC must be
7 or 1.  If it is 7, then the 33 kHz beam gets 1-out-of-4 bunches, and
the 10 kHz beam gets 1-out-of-13 bunches.  Note that these will overlap
every 52 bunches.  If we want to avoid overlaps, then we need to stagger
the extraction of the undulator beams from the LINAC beam.  So, we need
to remove a factor from the common spacing to use for staggering.  The
value of 7 has no other factors except 1.  The only answer is that the
bunch spacing down the LINAC must be 1, and the extraction of beam to
each undulator can be staggered using 2 out of the 7 phases of the
common spacing.  LINAC = 929 kHz.

Another example could be 33 kHz (spacing = 28) and 5 kHz (spacing =
182).  Now, these two spacings have a common factor of 14.  We could use
a factor of 2 from 14 to create the two phases of beam and keep the
factor of 7 as the fixed spacing down the LINAC.  LINAC = 132 kHz.

  

Considerations: control bits related to interleaved fixed rate patterns.

# Simultaneous Fixed and AC Rates

Two scenarios are considered here:

1.  We desire to generate fixed rate beam yet trigger a device in that
    beam line on the AC power line crossing when there is beam; or
2.  We desire to generate fixed rate beam to one destination and AC
    aligned beam to another destination.

## Fixed rate beam coinciding with an AC power line crossing

The prime example of this is the case where we generate fixed rate beam
down one of the undulator lines and want to trigger the XTCAV near a
power line crossing.  In order to maintain a stable phase relationship
between the XTCAV RF and the LCLS-II beam, the XTCAV must be triggered
on a sub-harmonic of 71kHz, the common subharmonic between LCLS-II and
LCLS-I.  <span style="color: rgb(255,0,0);">The AC power line is sampled
at 71 kHz for the requirement of maintaining such phase
relationships.</span>

If the beam is running at 71 kHz or a harmonic (higher frequency), then
beam is present on every AC power line trigger.  If the beam is running
at the Nth sub-harmonic of 71 kHz, then beam is present on every 1-in-N
AC power line triggers.  If the beam is not running at a harmonic or
sub-harmonic of 71 kHz, then the overlap is much less frequent and equal
to the bunch spacing; e.g. a 33 kHz beam (bunch spacing=28) will overlap
with 1-in-28 AC power line triggers.  This situation can be mitigated if
the device is allowed to trigger with looser alignment to the AC power
line but still maintaining the 71 kHz trigger alignment.  One way to
accomplish this is to configure the device trigger to be a logical AND
of

- the power line trigger with some larger coincidence window (compared
  to 14 us),
- the 71kHz marker, and
- the presence of beam

This trigger will fire on the 71 kHz marker when there is beam and it is
"near" a power line crossing.  The larger the coincidence window, the
greater the fraction of AC power line crossings that generate a trigger
with beam.  That factor is equal to exactly what multiple of 14 us the
coincidence window is set. 

The AC power line coincidence values are shown below for all fixed
rates.  Sub-harmonics of 71kHz are hi-lighted.

<table class="wrapped" style="width:100%;">
<colgroup>
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
</colgroup>
<tbody>
<tr>
<td>spacing</td>
<td>rate, Hz</td>
<td>AC %  </td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>spacing</td>
<td>rate, Hz</td>
<td>AC %  </td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>spacing</td>
<td>rate, Hz</td>
<td>AC %  </td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>spacing</td>
<td>rate, Hz</td>
<td>AC %  </td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>spacing</td>
<td>rate, Hz</td>
<td>AC %  </td>
</tr>
<tr>
<td>1</td>
<td>928571</td>
<td>100</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>70</td>
<td>13265</td>
<td>1.43</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">455</span></td>
<td><span style="color: rgb(0,0,255);">2040</span></td>
<td><span style="color: rgb(0,0,255);">2.86</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">2275</span></td>
<td><span style="color: rgb(0,0,255);">408</span></td>
<td><span style="color: rgb(0,0,255);">0.57</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>14000</td>
<td>66</td>
<td>0.01</td>
</tr>
<tr>
<td>2</td>
<td>464285</td>
<td>50</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>80</td>
<td>11607</td>
<td>1.25</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>500</td>
<td>1857</td>
<td>0.2</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2500</td>
<td>371</td>
<td>0.04</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">16250</span></td>
<td><span style="color: rgb(0,0,255);">57</span></td>
<td><span style="color: rgb(0,0,255);">0.08</span></td>
</tr>
<tr>
<td>4</td>
<td>232142</td>
<td>25</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">91</span></td>
<td><span style="color: rgb(0,0,255);">10204</span></td>
<td><span style="color: rgb(0,0,255);">14.29</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">520</span></td>
<td><span style="color: rgb(0,0,255);">1785</span></td>
<td><span style="color: rgb(0,0,255);">2.5</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">2600</span></td>
<td><span style="color: rgb(0,0,255);">357</span></td>
<td><span style="color: rgb(0,0,255);">0.5</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>17500</td>
<td>53</td>
<td>0.01</td>
</tr>
<tr>
<td>5</td>
<td>185714</td>
<td>20</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>100</td>
<td>9285</td>
<td>1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>560</td>
<td>1658</td>
<td>0.18</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2800</td>
<td>331</td>
<td>0.04</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">18200</span></td>
<td><span style="color: rgb(0,0,255);">51</span></td>
<td><span style="color: rgb(0,0,255);">0.07</span></td>
</tr>
<tr>
<td>7</td>
<td>132653</td>
<td>14.29</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">104</span></td>
<td><span style="color: rgb(0,0,255);">8928</span></td>
<td><span style="color: rgb(0,0,255);">12.5</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>625</td>
<td>1485</td>
<td>0.16</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">3250</span></td>
<td><span style="color: rgb(0,0,255);">285</span></td>
<td><span style="color: rgb(0,0,255);">0.4</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">22750</span></td>
<td><span style="color: rgb(0,0,255);">40</span></td>
<td><span style="color: rgb(0,0,255);">0.06</span></td>
</tr>
<tr>
<td>8</td>
<td>116071</td>
<td>12.5</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>112</td>
<td>8290</td>
<td>0.89</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">650</span></td>
<td><span style="color: rgb(0,0,255);">1428</span></td>
<td><span style="color: rgb(0,0,255);">2</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>3500</td>
<td>265</td>
<td>0.03</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">26000</span></td>
<td><span style="color: rgb(0,0,255);">35</span></td>
<td><span style="color: rgb(0,0,255);">0.05</span></td>
</tr>
<tr>
<td>10</td>
<td>92857</td>
<td>10</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>125</td>
<td>7428</td>
<td>0.8</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>700</td>
<td>1326</td>
<td>0.14</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">3640</span></td>
<td><span style="color: rgb(0,0,255);">255</span></td>
<td><span style="color: rgb(0,0,255);">0.36</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">32500</span></td>
<td><span style="color: rgb(0,0,255);">28</span></td>
<td><span style="color: rgb(0,0,255);">0.04</span></td>
</tr>
<tr>
<td><span style="color: rgb(0,0,255);">13</span></td>
<td><span style="color: rgb(0,0,255);">71428</span></td>
<td><span style="color: rgb(0,0,255);">100</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">130</span></td>
<td><span style="color: rgb(0,0,255);">7142</span></td>
<td><span style="color: rgb(0,0,255);">10</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">728</span></td>
<td><span style="color: rgb(0,0,255);">1275</span></td>
<td><span style="color: rgb(0,0,255);">1.79</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>4375</td>
<td>212</td>
<td>0.02</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>35000</td>
<td>26</td>
<td>0</td>
</tr>
<tr>
<td>14</td>
<td>66326</td>
<td>7.14</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>140</td>
<td>6632</td>
<td>0.71</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>875</td>
<td>1061</td>
<td>0.11</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">4550</span></td>
<td><span style="color: rgb(0,0,255);">204</span></td>
<td><span style="color: rgb(0,0,255);">0.29</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">36400</span></td>
<td><span style="color: rgb(0,0,255);">25</span></td>
<td><span style="color: rgb(0,0,255);">0.04</span></td>
</tr>
<tr>
<td>16</td>
<td>58035</td>
<td>6.25</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>175</td>
<td>5306</td>
<td>0.57</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">910</span></td>
<td><span style="color: rgb(0,0,255);">1020</span></td>
<td><span style="color: rgb(0,0,255);">1.43</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>5000</td>
<td>185</td>
<td>0.02</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">45500</span></td>
<td><span style="color: rgb(0,0,255);">20</span></td>
<td><span style="color: rgb(0,0,255);">0.03</span></td>
</tr>
<tr>
<td>20</td>
<td>46428</td>
<td>5</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">182</span></td>
<td><span style="color: rgb(0,0,255);">5102</span></td>
<td><span style="color: rgb(0,0,255);">7.14</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1000</td>
<td>928</td>
<td>0.1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">5200</span></td>
<td><span style="color: rgb(0,0,255);">178</span></td>
<td><span style="color: rgb(0,0,255);">0.25</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">56875</span></td>
<td><span style="color: rgb(0,0,255);">16</span></td>
<td><span style="color: rgb(0,0,255);">0.02</span></td>
</tr>
<tr>
<td>25</td>
<td>37142</td>
<td>4</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>200</td>
<td>4642</td>
<td>0.5</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">1040</span></td>
<td><span style="color: rgb(0,0,255);">892</span></td>
<td><span style="color: rgb(0,0,255);">1.25</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">6500</span></td>
<td><span style="color: rgb(0,0,255);">142</span></td>
<td><span style="color: rgb(0,0,255);">0.2</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">65000</span></td>
<td><span style="color: rgb(0,0,255);">14</span></td>
<td><span style="color: rgb(0,0,255);">0.02</span></td>
</tr>
<tr>
<td><span style="color: rgb(0,0,255);">26</span></td>
<td><span style="color: rgb(0,0,255);">35714</span></td>
<td><span style="color: rgb(0,0,255);">50</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">208</span></td>
<td><span style="color: rgb(0,0,255);">4464</span></td>
<td><span style="color: rgb(0,0,255);">6.25</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1250</td>
<td>742</td>
<td>0.08</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>7000</td>
<td>132</td>
<td>0.01</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>70000</td>
<td>13</td>
<td>0</td>
</tr>
<tr>
<td>28</td>
<td>33163</td>
<td>3.57</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>250</td>
<td>3714</td>
<td>0.4</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">1300</span></td>
<td><span style="color: rgb(0,0,255);">714</span></td>
<td><span style="color: rgb(0,0,255);">1</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">7280</span></td>
<td><span style="color: rgb(0,0,255);">127</span></td>
<td><span style="color: rgb(0,0,255);">0.18</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">91000</span></td>
<td><span style="color: rgb(0,0,255);">10</span></td>
<td><span style="color: rgb(0,0,255);">0.01</span></td>
</tr>
<tr>
<td>35</td>
<td>26530</td>
<td>2.86</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">260</span></td>
<td><span style="color: rgb(0,0,255);">3571</span></td>
<td><span style="color: rgb(0,0,255);">5</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1400</td>
<td>663</td>
<td>0.07</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">8125</span></td>
<td><span style="color: rgb(0,0,255);">114</span></td>
<td><span style="color: rgb(0,0,255);">0.16</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">113750</span></td>
<td><span style="color: rgb(0,0,255);">8</span></td>
<td><span style="color: rgb(0,0,255);">0.01</span></td>
</tr>
<tr>
<td>40</td>
<td>23214</td>
<td>2.5</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>280</td>
<td>3316</td>
<td>0.36</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">1456</span></td>
<td><span style="color: rgb(0,0,255);">637</span></td>
<td><span style="color: rgb(0,0,255);">0.89</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>8750</td>
<td>106</td>
<td>0.01</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">130000</span></td>
<td><span style="color: rgb(0,0,255);">7</span></td>
<td><span style="color: rgb(0,0,255);">0.01</span></td>
</tr>
<tr>
<td>50</td>
<td>18571</td>
<td>2</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">325</span></td>
<td><span style="color: rgb(0,0,255);">2857</span></td>
<td><span style="color: rgb(0,0,255);">4</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">1625</span></td>
<td><span style="color: rgb(0,0,255);">571</span></td>
<td><span style="color: rgb(0,0,255);">0.8</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">9100</span></td>
<td><span style="color: rgb(0,0,255);">102</span></td>
<td><span style="color: rgb(0,0,255);">0.14</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">182000</span></td>
<td><span style="color: rgb(0,0,255);">5</span></td>
<td><span style="color: rgb(0,0,255);">0.01</span></td>
</tr>
<tr>
<td><span style="color: rgb(0,0,255);">52</span></td>
<td><span style="color: rgb(0,0,255);">17857</span></td>
<td><span style="color: rgb(0,0,255);">25</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>350</td>
<td>2653</td>
<td>0.29</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>1750</td>
<td>530</td>
<td>0.06</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>10000</td>
<td>92</td>
<td>0.01</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">227500</span></td>
<td><span style="color: rgb(0,0,255);">4</span></td>
<td><span style="color: rgb(0,0,255);">0.01</span></td>
</tr>
<tr>
<td>56</td>
<td>16581</td>
<td>1.79</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">364</span></td>
<td><span style="color: rgb(0,0,255);">2551</span></td>
<td><span style="color: rgb(0,0,255);">3.57</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">1820</span></td>
<td><span style="color: rgb(0,0,255);">510</span></td>
<td><span style="color: rgb(0,0,255);">0.71</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">11375</span></td>
<td><span style="color: rgb(0,0,255);">81</span></td>
<td><span style="color: rgb(0,0,255);">0.11</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">455000</span></td>
<td><span style="color: rgb(0,0,255);">2</span></td>
<td><span style="color: rgb(0,0,255);">0</span></td>
</tr>
<tr>
<td><span style="color: rgb(0,0,255);">65</span></td>
<td><span style="color: rgb(0,0,255);">14285</span></td>
<td><span style="color: rgb(0,0,255);">20</span></td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>400</td>
<td>2321</td>
<td>0.25</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>2000</td>
<td>464</td>
<td>0.05</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td>13000</td>
<td>71</td>
<td>0.1</td>
<td class="highlight-grey" data-highlight-colour="grey"
title="Background color : "><br />
</td>
<td><span style="color: rgb(0,0,255);">910000</span></td>
<td><span style="color: rgb(0,0,255);">1</span></td>
<td><span style="color: rgb(0,0,255);">0</span></td>
</tr>
</tbody>
</table>

### Considerations

If a complex trigger ( fixed rate = 71kHz + beam AND ac rate with wide
window ) is used, how do acquisition systems know when the XTCAV data is
expected?  XPM readout group triggering can be modified.  So can BSA
triggering (in TPG).  Might be worth it if there is benefit to other
scenarios.

## Generating Fixed Rate beam to one destination and AC Rate beam to another

The best example for this is the generation of fixed rate beam down the
LINAC and AC aligned beam to the DIAG0 line.  The DIAG0 line has an
S-band TCAV that requires the beam is aligned to the power line.  This
breaks down into two scenarios:

1.   The fixed rate beam is a sub-harmonic of 71 kHz.  In this case the
    two beam requests can be staggered  from the 71 kHz marker with the
    AC aligned rates on the mark.  
    <span style="color: rgb(255,0,0);">Do we require fixed period
    bunches from the injector?</span>
    1.  If so, then 71 kHz is the natural choice for injector rate so
        the DIAG0 line can satisfy each of its AC aligned bunches, and
        the remainder of beam will go down the LINAC to be distributed
        by downstream kickers.
    2.  If not, the injector can generate the sum of the fixed rate beam
        and the AC aligned beam. Beam downstream of DIAG0 will be fixed
        spacing.
2.   The fixed rate beam is not a sub-harmonic of 71 kHz. 
    <span style="color: rgb(255,0,0);">Do we allow the AC beam
    destination and fixed rate destination to steal from one
    another?</span>
    1.  If so, the steal will occur on average at a predictable rate. 
        The rate of overlap is given by multiplying the AC beam rate by
        the "AC %" in the relevant fixed rate from the table above.
    2.  If not, we could consider detecting the overlaps in real-time
        and delay the AC aligned trigger by one 71 kHz period.  If there
        are more fixed rate beams in the pattern, then the algorithm may
        have to step through several 71 kHz periods to find a vacancy
        perhaps with a maximum delay before abandoning beam generation
        from that AC cycle.  (Some devices may need to still fire a
        standby trigger at the configured AC rate to maintain thermal
        stability, so such a trigger should be generated in the
        abandoned beam situation.). This requires a firmware change in
        the TPG where the "arbitration module", which currently only
        resolves overlaps by engine priority, will also perform the
        caching of unsatisfied AC beam requests and attempt to insert
        them in coincidence with the 71 kHz marker for a limited number
        of attempts.  Also, the allow table sequences can't predict when
        this stepping occurs, so the MPS slow mitigation strategy will
        have to be implemented in another scheme.

## Generating AC aligned beam to more than one destination

The primary example for this is AC aligned delivery to the DIAG0 line
and fixed rate delivery to one of the undulators where XTCAV usage is
desired.  Again, there are a few scenarios:

1.   The fixed rate is a sub-harmonic of 71 kHz.  In this case, the
    delivery to DIAG0 can be staggered with respect to the delivery to
    the undulator line, and the undulator line can overlap with the AC
    markers if a pattern offset is allowed for one of the two
    destinations.  For example, the DIAG0 delivery could be configured
    to deliver with a one-bucket delay with respect to the AC markers,
    and the undulator delivery could be configured to deliver on the 71
    kHz mark (or its subharmonic).  Then, delivery to the destinations
    never overlap, the undulator delivery overlaps with the AC marker
    maximally, and both destinations have a fixed phase relationship
    with 476 MHz (equivalent to the 71 kHz marker).
2.  The fixed rate is not a sub-harmonic of 71 kHz and bunch stealing is
    not allowed.  In this case, the fixed rate delivery takes priority
    (it cannot be delayed) and the DIAG0 delivery can wait for an
    opportunity on later 71 kHz markers when there is an overlap.  Note
    that the overlap is typically rare in this case, and the delivery to
    DIAG0 will be rarely interrupted as computed in the table above.
3.  The fixed rate is not a sub-harmonic of 71 kHz and bunch stealing is
    allowed.  In this case, the priority can be configured to prefer
    either destination, and the delivery/triggering of the other
    destination can either be cached and retried as described or
    dropped.  Again, the overlap is likely small.

  
