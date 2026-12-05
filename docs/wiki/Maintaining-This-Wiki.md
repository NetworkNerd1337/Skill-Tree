# Maintaining This Wiki

## Where the pages live

The wiki pages live in the repo under `docs/wiki/`, as plain
Markdown files. The wiki on GitHub is a published copy. Edit
the files in the repo, never the pages in the wiki editor:
the next publish overwrites anything edited directly in the
wiki.

## How publishing works

The workflow `.github/workflows/wiki.yml` publishes the wiki
on every push to `main` that touches `docs/wiki/`. It checks
out the repo, copies the pages into a checkout of the wiki
repo, commits, and pushes. It can also be run by hand from
the Actions tab.

## The first page problem

The wiki git repo does not exist until its first page is
created. Before the first publish, someone has to create a
page in the GitHub UI, on the Wiki tab. Until that page
exists, the workflow fails with a clear message saying the
wiki repo does not exist yet. Create the page, re-run the
workflow, and it publishes.

## The Next chain

Every page ends with a `Next:` link to the next page, and the
last page links back to Home, so the chain closes. When you
add a page, put it in the chain: link the previous page to
it, and link it to the next page. When you remove a page,
repair the chain around it. The reading order is listed in
[Reading Order](Reading-Order).

## Page rules

- File names use the page title with hyphens: `The-Idea.md`
  for "The Idea".
- Link to other pages by file name, without the extension:
  `[The Idea](The-Idea)`.
- Link to repo files by relative path from `docs/wiki/`, for
  example `[the format spec](../../docs/FORMAT.md)`.
- Keep pages short enough to read in one sitting. If a page
  grows past that, split it and fix the chain.

Next: [Home](Home)
