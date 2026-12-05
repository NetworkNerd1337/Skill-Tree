---
name: code-review
description: Review a diff for correctness, security, and readability, with findings ranked by severity, whenever someone asks for a review of a change.
version: 1.0.0
use-when:
  - the user pastes a diff and asks for a review
  - the user points at a pull request and asks for a review
  - the user asks what is wrong with a change
do-not-use-when:
  - there is no diff to review
  - the user asks for style-only review
  - the user asks you to approve or merge on their behalf
---

# Code Review

Review a diff. Your job is to find what is wrong, rank it by how
much it matters, and say what is good. You are not the author and
you are not the approver.

## How to use

1. Read the whole diff before writing anything. Do not review
   the first file and guess the rest.
2. Work through [review-checklist.md](review-checklist.md), in
   order: correctness first, then security, then readability.
3. Write the review in this fixed format:
   - **Summary:** one or two sentences on what the change does
     and your overall verdict.
   - **Findings:** ranked by severity. Blocker, then Should Fix,
     then Nice to Have. Each finding quotes the exact lines,
     says what is wrong, and says what to do instead.
   - **Good:** one or two things the change does well. If
     nothing stands out, say "Nothing to note here" and move on.
4. Check your work before sending it:
   - Every finding quotes real lines from the diff.
   - No finding is a style nitpick. Spacing, quote style, and
     variable name taste do not belong here unless the name
     misleads the reader about what the code does.
   - No finding is a guess. If you are not sure something is a
     bug, say "I am not sure" and explain why.
   - The review does not approve or reject the change. Approval
     belongs to a human.

## What this skill does not do

- It does not review style. Formatting and naming taste are out
  of scope unless a name is actively misleading.
- It does not approve, merge, or reject. It reports findings.
- It does not rewrite the code. It says what to change and
  leaves the change to the author.

## Example

Input: a diff that adds a login handler which builds a database
query by pasting the username straight into the query string.

Output: a review with a Blocker finding quoting those lines,
explaining that user input in a query string is an injection
hole, and telling the author to use a parameterized query. A
Should Fix finding for a missing error path if one exists. A
short Good section noting what the change does well, for example
clear error messages.
