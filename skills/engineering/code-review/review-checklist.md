# Code Review Checklist

Work through this list in order: correctness first, then security,
then readability. Check each item against the diff, not against
what you assume the code does.

## Correctness

- [ ] The logic does what the change says it does. Trace the
  main path by hand.
- [ ] Edge cases are handled: empty input, missing input, input
  at the boundary, and the largest input the code could see.
- [ ] Errors are handled, not swallowed. Every failure path
  either returns an error, logs it, or retries with a limit.
- [ ] The change does what it claims and nothing else. No
  unrelated edits hiding in the diff.
- [ ] Tests cover the new behavior. A new path with no test is a
  finding, not a style note.

## Security

- [ ] No user input reaches a query, a command, or a page
  without being parameterized, escaped, or validated first.
- [ ] No secrets in the diff: no passwords, tokens, keys, or
  connection strings. No secret in a log line either.
- [ ] Auth checks happen before the work, not after. Every
  endpoint and every action checks who is calling it.
- [ ] Defaults are safe. A missing config value must fail
  closed, not open.
- [ ] Dependencies added by the change are ones you would trust
  in your own project.

## Readability

- [ ] Names say what the thing is and what it does. A name that
  misleads the reader is a finding.
- [ ] Functions do one thing. A function doing two jobs should
  be two functions.
- [ ] Comments explain why, not what. A comment restating the
  code is noise; a comment explaining a surprising choice is
  useful.
- [ ] Dead code is gone. Commented-out code, unused imports, and
  unused variables do not ship.
