---
name: incident-report
description: Turn rough incident notes into a structured incident report with timeline, impact, root cause, and action items, whenever something broke and needs writing up.
version: 1.0.0
use-when:
  - the user gives rough notes about something that broke
  - the user asks for a post-incident write-up
  - the user wants a timeline of an outage
do-not-use-when:
  - there was no incident (a planned change or a feature request)
  - the user asks for a live investigation
  - the user asks for blame or a personnel review
---

# Incident Report

Turn rough notes about an incident into a structured report. The
report is for the people who have to fix the problem and stop it
happening again. It is not a story and it is not a verdict.

## How to use

1. Read the notes. Pull out the facts: what broke, when it
   started, when it ended, who was affected, and what was done
   about it.
2. Build the timeline first. One line per event, in order, with
   a time on each line. Use the times the user gave you. If a
   time is missing, write "time unknown" instead of guessing.
3. Write the report using [report-template.md](report-template.md).
   Fill in every section. A section with nothing to say gets
   "None" or "Unknown", never a blank.
4. State the impact in plain terms: who could not do what, for
   how long. Numbers beat adjectives. "50 users could not log
   in for 40 minutes" beats "a major outage".
5. Write the root cause only from evidence in the notes. If the
   notes do not prove a cause, write "Unknown" and say what
   would prove it.
6. End with action items. Every action item needs an owner and a
   due date. An action item with no owner is a wish, not a task.
   If the user did not name an owner, leave the owner blank and
   say so.
7. Read the finished report once and check it:
   - Every time in the timeline appears in order.
   - No name, time, or cause appears that the notes did not give
     you.
   - Every action item has an owner or an explicit blank.

## What this skill does not do

- It does not investigate. It writes up what the notes say. If
  the user wants you to find the cause, say so and stop.
- It does not assign blame. The report describes what happened
  and what to fix, not who to fault.
- It does not invent times, names, or causes. When a fact is
  missing, the report says it is missing.

## Example

Input: rough chat messages saying the checkout page returned
errors from 14:02 to 14:47, the team restarted the payment
service at 14:20, and errors stopped at 14:47.

Output: a report with a four-line timeline (14:02 errors start,
14:20 restart, 14:47 errors stop, plus a line for when the
incident was declared if the notes give it), impact stated as
"checkout unavailable for 45 minutes", root cause "Unknown" with
a note that the restart clearing the errors points at the
payment service but does not prove it, and action items with
owners and dates taken from the notes.
