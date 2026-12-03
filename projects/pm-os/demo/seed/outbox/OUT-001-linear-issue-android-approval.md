---
id: OUT-001
type: outbox
title: Make a Linear issue: Android swap approval does nothing after 4.12
status: draft
tool: linear
created: {{D-1}}
updated: {{D-1}}
links: [INS-005, ANL-001]
---

# OUT-001: Make a Linear issue: Android swap approval does nothing after 4.12

## Tool
linear

## Action
Linear MCP: create issue in team "Mobile".

## Payload
```
Title: Android: swap approve button does nothing since 4.12
Priority: Urgent
Description: Since release 4.12, managers cannot approve swaps on Android. Approval rate fell from about 78% to about 41% (ANL-001). Tickets: subject "Approve button does nothing on Android". Customer call: sources/calls/call-08-A-1213.md.
```

## Reason
INS-005 and ANL-001. This bug works against the goal "swap approval under 4 hours".

## Result
Demo mode: type `approve OUT-001` to see the approval log. No tool is called in demo mode.
