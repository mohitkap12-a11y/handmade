# Test results

Run on 27 December 2026. Version 1 is commit `9e0482a`. Both versions ran on the same files.

## Planted problems

`python3 benchmarks/score.py` runs the scanner on `benchmarks/fixtures/`, where each problem is marked with a comment. Version 1 found 55 of 55. Version 2 found 89 of 89: the same 55, and 34 for the new rules. Neither reported anything else.

This is a regression test. The problems were written with the rules, so it can't show how the scanner does on your code. `chosen-look/` holds near misses (a stripe on a quote, a floating menu with a border and a shadow) that must stay quiet.

## Samples kept aside

Before writing any rule for the AI look, we fixed two lists of files and did not open them. The rules were tuned only on our own fixtures and on a separate set of 62 pages. The numbers are from the **first** run on the lists.

| | Version 1 | Version 2 |
|---|---|---|
| **33 samples of the AI look**, with at least one lead | 5 | 24 |
| of those, the 3 that are whole pages | 2 | 3 |
| **85 pages made by people before June 2022**, called AI-made (rule A0) | no such rule | 0 |
| the same 85, with any lead about looks or copy | 2 | 4 |
| **10 near misses** made to be left alone, with any lead | 3 | 7 |

After that run we opened three of the missed samples and fixed one gap, styles written in `style="…"` attributes. The count is now 26 of 33. The published number stays at 24, because after that the samples were no longer unseen.

**Read these with care**

- 30 of the 33 samples, and the 10 near misses, are test files from [impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0). They were written for its rules, which often measure the rendered page. We knew the names and descriptions of those rules, though not the files. The other three are sample pages from hallmark and no-slop-design.
- A sample counts as found when the scanner says anything about its look, even if it isn't the tell the sample was made for.
- Most of the samples show one tell. Version 2 reports a single tell as P3, a question. 9 of the 33 reach P2.
- The 85 pages are 40 CSS Zen Garden designs, 40 Tachyons components and 5 small sites (Tufte CSS, Simple.css, Clean Blog, animate.css, Web Design in 4 Minutes). They are older than today's AI look, so passing them is easier than telling a tasteful human page of 2026 from a generated one.
- The 7 near misses flagged are the weak spot. All but four of them are P3 questions. The scanner can't see that something is never painted, or that a label has a job.

The files belong to their authors and aren't copied here.

## Real repositories, version 1 only

In December 2026 version 1 reported 9 leads in GitHub CLI (671 files), 17 in Maccy (120) and 16 in taxonomy, a Next.js template (150), with tests left out. These have not been run again with version 2.

## Not run

- **`claude plugin eval .`**, the agent with and without the plugin. It uses the owner's Claude usage, so there are no published results yet. This is the test that would show whether the guidance makes better interfaces, and until it is run, nobody should claim that it does.
- **People.** No usability test has been done with the plugin or its website.
