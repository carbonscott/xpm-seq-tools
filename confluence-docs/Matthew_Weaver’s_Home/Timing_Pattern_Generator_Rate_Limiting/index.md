---
title: "Timing Pattern Generator Rate Limiting"
confluence_page_id: "396385949"
confluence_url: "https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=396385949"
version: 1
last_modified: "2023-09-15T10:47:53.000-07:00"
author: "Matthew Weaver"
parent_page: "Matthew Weaver’s Home"
parent_page_id: "263756508"
breadcrumb: "Matthew Weaver’s Home > Timing Pattern Generator Rate Limiting"
---

Software injection:  config.syncClass, config.syncJump

if manReset = 1 then

    newClass = (r.mpsLatch \< config.syncClass or config.syncJump=0) ?
r.mpsLatch : config.syncClass  
    addr  \<= config.mpsJump(newClass)  
    class \<= config.mpsClass(newClass)

end if;

if (mpsFault='1') then – mps.strobe  
    v.mpsLatch := mpsClass;  
end if;
