# What's weak

The full list of limits, ranked by how much each one could change what this repo shows,
largest first.

| Rank | Weakness | How much it could change the result | What was done |
|---|---|---|---|
| 1 | The template is proven on one toy example with synthetic data. No real project has used it for a hard problem yet. | Large. A rule that works on a toy can still be wrong or too strict for real data and a real model. | Nothing yet. Each real project that uses it is the next test. |
| 2 | `STANDARD.md` still carries a "DRAFT: Iliya to edit" line, and the README says so. | Medium. Readers cannot tell which rules I have reviewed and which I have not. | Left as it is until I edit it. The writing-style rules were rewritten as my own in the second release. |
| 3 | The checks are regular expressions and a reading-grade formula. They catch patterns, not meaning. | Medium. A page can pass every check and still be unclear or padded. | Listed in `tools/README.md`. A person still reads each page. |
| 4 | The claims check can match a number to any number in its source file, so a wrong row can pass if the value appears elsewhere in the file. | Small to medium. | Rows point at one JSON key where possible. No stricter matching yet. |
| 5 | On some Windows consoles, `writing_style_check.py` shows an em dash in its output as a broken character. The flag is still found and the exit code is right. | Small. It affects the look of the output only. | Not fixed. It needs a change to the tool and a regenerated example. |
| 6 | The web link check (lychee) only runs in CI, so a broken outside link shows up after a push, not before. | Small. | `tools/README.md` shows the command. Not part of `uv run pytest`. |
