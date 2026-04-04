---
title: "ASC Laser Locker Development"
confluence_page_id: "326518000"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=326518000"
version: 3
last_modified: "2021-12-01T18:30:17.000-08:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > ASC Laser Locker Development"
---

shm: shm-hpl-atca01

host: ctl-hpl-srv01

atca ip: 10.0.2.102

sw deployment:

Copied app directory to  
/tmp/weaver/atcaRflab/atcaRflab-git/startup/ascLab

./launch

Changed envPaths to point to EPICS builds in PCDS filesystem.  
Modified st.cmd to include appropriate modules.  
Modifying yaml to include expected modules (Sysgen, LlrfDemod, ...)  
Commented out drivers and dbLoads for modules that cant work.

Long range plan for software development and deployment is within
ACS/PCDS collaboration.

  

Next:

Should load lcls2-pcav firmware until laser locker image is ready. 
ATCA/RFCommon modules plus yaml will match.  
Later need to update lcls-mr-llrf module structure to match
expectations.  Perhaps hls target is already correct.

  

source /reg/g/pcds/setup/epicsenv-7.0.3.1-2.0.sh   
export EPICS_CA_SERVER_PORT=5066

> bash-4.2$ cainfo iocRfLab:RELEASE00
>
>     iocRfLab:RELEASE00
>
>         State:            connected
>
>         Host:             172.21.64.132:5066
>
>         Access:           read, write
>
>         Native data type: DBF_STRING
>
>         Request type:     DBR_STRING
>
>         Element count:    1

/tmp/weaver/atcaRflab/atcaRflab-git/edm

bash-4.2\$ ./launch.ascLab 

  

  
