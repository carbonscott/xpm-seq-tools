---
title: "Phase Cavity at High Rates"
confluence_page_id: "353752537"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=353752537"
version: 4
last_modified: "2023-08-17T06:22:57.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Phase Cavity at High Rates"
---

The phase cavity response rings for longer than 1 microsecond.  At high
rates, the response of the cavity to prior pulses must be deconvolved
from the measured response to extract the amplitude and phase of the
current bunch.

NC Cavity response after mixing with 2771 MHz LO.  The full scale is ~4
microseconds.  The green box indicates 1 MHz spacing of beam bunches.

Mean decay time is 0.713 us.  
e<sup>-1.076/0.713</sup> = 0.22 decay @ 1 bucket spacing (1.076 us)

The ADC sampling is an integer harmonic of the bunch frequency:
f<sub>ADC</sub>/f<sub>Bunch</sub> = 351MHz/929kHz = 378 (in phase), but
the cavity resonant frequency varies with temperature and is not. 
Consequently, the phase of the response from the previous bunch will
depend upon temperature.

The current bunch response (red) interferes with the previous bunch
response (green) to create a constructive/destructive interference
(blue) depending on the relative phase of previous bunch response after
a one bunch interval of time.

Simulation of response interference for cavity frequencies at values of
2600, 2600.2, 2600.4, ..., 2601.4 MHz.

Resulting phase perturbation extracted from the response as a function
of cavity frequency (2600 to 2601.55 MHz) when the charge of the current
bunch and previous bunch are assumed equal and the separation is 1.076
us.  The simulated perturbation in response differs slightly from that
of a simple cosine term.  Note that the desired phase measurement
resolution is 10 fs or 0.16 mrad - about a factor of 1/1000th of the
perturbation.  Given the NC cavity exponential decay parameter, a bunch
spacing of 6 buckets (6.456 us) gives a perturbation of 0.12 mrad in the
measurement.  The SC cavity parameters have yet to be measured.

# What can be done

Corrections could be computed from the expected behavior of the
perturbation, which would require careful cavity frequency monitoring. 
Perhaps the cavity decay parameter could be tuned as well.  The
corrections need not be applied in firmware.  The software needs only to
know the cavity frequency, the cavity mean decay time, and the current
and previous charge/amplitude measurements (and separation in
time/number of buckets).  The precision likely will still suffer at \<
3-4 bucket spacing.

  

  
