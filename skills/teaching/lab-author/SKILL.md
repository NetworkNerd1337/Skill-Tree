---
name: lab-author
description: Write a hands-on lab in the Breaking Prod formula, one real thing to break and fix, free and laptop-only, whenever someone asks for training a beginner can run.
version: 1.0.0
use-when:
  - the user asks for a lab or hands-on exercise
  - the user names a topic to teach by breaking and fixing
  - the user wants training content for beginners
do-not-use-when:
  - the user asks for reading-only documentation
  - the topic cannot be done free on a laptop
  - the target learner is advanced-only
---

# Lab Author

Write a hands-on lab in the Breaking Prod formula. A lab is not a
page to read. It is a thing to run, break, and fix, on a laptop,
for free, by someone who is still learning.

## How to use

1. Pick one real thing to break and fix. One lab, one break, one
   fix. If the topic needs two breaks, it needs two labs.
2. Check the topic fits the formula before you write anything:
   - Free. No cloud bill, no license, no trial.
   - Laptop-only. No extra hardware, no hosted service the
     learner has to sign up for.
   - Beginner to intermediate. A learner who knows the basics
     can finish it with the lab alone.
   - Real. The learner runs real tools against a real setup,
     not a simulation and not a reading exercise.
   If the topic fails any of these, say so and stop.
3. Write the lab using [lab-outline.md](lab-outline.md). Follow
   its sections in order.
4. Every step the learner takes must have a way to check it.
   A command to run, output to compare, or a page to load. A
   step with no check is a step the learner cannot tell they
   finished.
5. End every lab with a "Check your work" section: a short list
   of checks the learner runs to prove the lab is done. No lab
   ships without it.
6. Write in plain language. Short sentences. Direct orders.
   Define every term the first time you use it.
7. Read the finished lab once and check it:
   - The break is real: the learner can make it happen, and
     the fix is real: the learner can make it stop.
   - Every command in the lab is one you would run yourself.
   - The lab says what the learner needs installed before they
     start, and nothing else.

## What this skill does not do

- It does not write reading-only documentation. If the user wants
  a guide to read, that is a different job.
- It does not write labs that need paid services, cloud accounts,
  or hardware the learner does not have.
- It does not write advanced-only labs. The formula targets
  beginners and intermediates.

## Example

Input: "Write a lab on DNS caching."

Output: a lab with a small local DNS setup the learner runs in
containers, a step where the learner watches a cached answer
come back with a falling TTL, a break step where a stale record
is served after a change, a fix step where the learner clears
the cache and proves the new answer, and a "Check your work"
section with the exact commands to prove each part.
