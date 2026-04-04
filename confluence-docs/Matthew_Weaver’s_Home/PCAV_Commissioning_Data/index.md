---
title: "PCAV Commissioning Data"
confluence_page_id: "284328555"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=284328555"
version: 11
last_modified: "2020-08-10T11:29:33.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > PCAV Commissioning Data"
children:
  - "PCAV Data for LINAC Locking Diagnosis"
---

Two types of data were recorded during the two shifts of phase cavity
commissioning: raw waveform data and scalar PV data.  The raw waveform
data was synchronously (timestamps match across channels) acquired at up
to 10Hz, while the scalar data was semi-synchronously (data acquired
from same beam pulse, but timestamps are not exact between channels)
acquired at 1Hz.  The data are tar'd and stored on
pc95621:/scratch/pcav\*.tgz.

# Cavity Response

A typical waveform from the digitized cavity signal is shown below. 
Within the electronics, the signal is mixed with a 2771 MHz LO and low
pass filtered prior to digitization by 16-bit 357 Msample/sec
digitizer.  The LO is locked to the 2856 MHz RF reference, and the ADC
sampling clock is locked to the 119 MHz event timing clock.  The
high-frequency ringing and exponential decay of the signal can be
clearly seen..

# Fits

A fit of the form 

with parameters (A,Tau,Fcav,Phi,Ax,Phix,Offset) was applied to the raw
waveform data to extract the evolution of the cavity frequencies and
phase as a function of time.  This serves as a basis for comparing
results from either the measured response from the installed firmware or
the simulated response to firmware algorithms.  Because the waveform
shape during the initial signal impulse is influenced by the filtering
electronics, the fit was performed over the sample range (250,1250);
i.e. the sample range 250-1250 in the plots above is mapped to the
sample range 0-1000 in the plot below.  Fitting to an earlier sample
range shows significant residuals in the fit result.

 

The ADC channels were mapped as follows:

|        |      |             |                |            |
|--------|------|-------------|----------------|------------|
| cavity | port | ADC channel | DaqMux channel | plot color |
| 0      | 0    | 1           | 1              | red        |
| 0      | 1    | 3           | 3              | blue       |
| 1      | 0    | 6           | 4              | green      |
| 1      | 1    | 8           | 6              | yellow     |

(From 07/06/2020)

 

 

The linear slope of 0.8 rad / 0.3 MHz in the phase vs frequency plot is
an artifact of the fit range beginning at sample 250.  It indicates
"time zero" for the signal actually begins or 151 samples earlier. 
Inspection of the raw waveform plots indicates this is a good estimate
for the onset of the cavity response.

After correcting for time zero, the frequency dependence is no longer
significant.  The remaining time dependent features breakdown into two
categories - cavity dependent and channel dependent.  There is a
channel-dependent shift that occurs between 16:45 and 17:30.  No cavity
heating was applied in this period, but the attenuator settings for
channel 1(red) and 3(green) were changed to amplify the signal.  After
that, the remaining phase movements appear to be entirely cavity
dependent; i.e. both channels belonging to the same cavity move
together.

# Resolution from the Fits

Some raw waveform data was taken under conditions where the cavity was
not heated.  The fits were applied to the raw waveforms to estimate the
possible resolution (method-dependent).  The plots below indicate that
the 4 cavity signals drift together during this time period.  Comparison
between the 4 measurements shows a cavity impulse phase measurement
resolution of approximately 0.4 mrad or 20 fs.  No frequency dependence
to the drift was observed.

 

 

 

 

 

 

 

# Resolution from the Scalars

 

# Comparison of the Fits and Scalars

Comparison of the fit results (red) with the scalar pvs from the running
firmware (green).  The results are plotted as measured phase minus
median phase for each dataset (about 2 minutes) on the first plot window
and cavity frequency - median cavity frequency on the second plot
window.  The cavity frequency from the scalar pvs was estimated as the
difference in the second window phase and the first window phase scaled
by an arbitrary(?) factor to match the fit results.  At the beginning of
each dataset a new complex window was loaded from alternating channels
of the cavity currently being heated; for example, the first several
datasets alternated between channels 1 and 4, while the last several
datasets alternated between channels 3 and 6.  Simulation suggested that
the complex window needed to be reprogrammed at these intervals because
of the limited range in frequency change for a given window.  The data
correlation looks very good with the exception of a slight scaling
difference, which could be related to the changing cavity frequencies. 
The fact that complex windows were set from alternating channels doesn't
appear to be significant, which suggests the simulation may have been
wrong.  Also, it's not clear that a simple average of the phase
measurement from the two complex windows is the correct weighting.

 

# August 4 Commissioning of Xu Firmware

 

Settings for the offset frequency and integration windows.  Note that
the offset frequency calculation was programmed for 32-bit NCO phase
adjust register, and the register itself was recently changed to 26-bit
range; thus, the input frequency is scaled down by a factor of 64 from
its true value (~4 MHz) in order to get the correct register setting.

Raw waveform displays for cavity 1 probe 1 (Ch0), cavity 2 probe 1
(Ch1), and the RF reference (Ch2).  This data was acquired at 1 Hz as
input to the above described fits for validation.

Displays of the cavity 1 probe 1 DC I waveform, DC Q waveform,
integration counter, and ??  The shot by shot (120 Hz) processed results
were recorded from the BLD stream.  

 

## Fit Results

The results from fits to the 1Hz acquired raw waveforms is shown below.

 

 

 

History of the cavity frequency during the shift.  A small increase in
the cavity temperature is observed as beam delivery continued steadily.

 

The residual phase shift as a function of cavity frequency.  Corrections
for the primary frequency dependence are negligible.

History of the phase measurement from the raw waveform fits. 
Measurements from the two cavities track well.

## Firmware Processed Results

History of the phase measurement from the BLD stream data for all 4
cavity probe signals assuming a least significant bit value of pi /
2\*\*15 rad.

 

Amplitude measurements from the BLD stream data.

 

Phase measurements of a brief anomaly from the raw waveform fits and BLD
stream data.

 

# Frequency Feedback Script

A python script runs performing the above fit once per second and
generates results every 120 seconds.  The 120 second averages are shown
below.

 

 

 

 

 

 

 
