---
name: citation-checker
description: Verify in-text citations against reference lists and check DOI or ISBN formatting. Use when reviewing academic drafts or bibliography entries.
allowed_tools: [lookup_course_note, read_file]
---
# Citation Checker Skill

## Procedure
1. Extract all in-text author-year citations matching `(Author, YYYY)` or `Author (YYYY)`.
2. Extract all entries from the References section.
3. Flag any in-text citation missing from References and any uncited reference entry.
4. Check every journal entry for a valid `https://doi.org/` link or `ISBN` for books.
5. Never invent a missing DOI or author name; mark unverified entries as `NEEDS_VERIFICATION`.
