# VendorWatch demo guide

## Setup
1. In this folder, run `pip install -r requirements.txt` and `python scripts/impact.py reset`.
2. GitHub: push this folder to praneethdevaki/vendorwatch-demo.
3. Jira: done. Project VendorWatch (key `VEN`) has the epic VEN-1 and four backlog tasks.
4. WorkBuddy: connect Jira and GitHub under Connectors. Open this folder as the workspace.
5. Copy `skills/vendor-change-triage` into WorkBuddy's skills folder (`~/.workbuddy/skills/`)
   or upload it from the Skills screen.
6. Open `dashboard.html` in a browser. It refreshes every 3 seconds.

## Smoke test first
Ask WorkBuddy: "List the issues in Jira project VEN" and "Run python scripts/impact.py reset".
If either fails, fix that before anything else.

## 3 minute script
| Time | Say | Do |
|---|---|---|
| 0:00 | "Vendors change their APIs and teams find out when customers break." | Show empty dashboard and the VEN backlog |
| 0:25 | "One instruction." | Prompt: `Use vendor-change-triage to check all vendor docs` |
| 1:00 | "HubSpot retiring v1 OAuth breaks three actions. Here are the files and lines." | Show the table |
| 1:30 | "QuickBooks only added a new API, so it stays quiet." | Point at "No action" |
| 1:50 | "Nothing is created without me." | Approve the ticket |
| 2:20 | "Ticket, owner context and revenue at risk." | Open Jira, then dashboard |
| 2:40 | "Run it again: no duplicates." | Prompt: `Check the vendor docs again` |

## Before each rehearsal
Run `python scripts/impact.py reset` and delete the tickets labelled `vc-HS-001` and `vc-SF-001`.
Record one clean run as a backup video.
