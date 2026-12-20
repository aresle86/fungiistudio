# Write-ups for film pages

One file per film, named after the film's `id` in `data/site.js` (for example `noa.md` → `work/noa.html`).
Then run `python3 tools/build-work.py` and commit what it writes.

A file that starts with

    ---
    status: draft
    ---

stays off the live site (it shows only in a preview built with `--preview`). Delete those three lines to publish it.

What the file can hold:

    ## A heading
    A paragraph. **Bold**, *italic*, [a link](https://example.com).

    ![What the picture shows](../media/extreme-blocking-01.jpg "Caption under the picture")

    - a list item
    > A quote that stands out

Pictures go in `media/` (JPEG or PNG, under about 300 KB each) and are linked as `../media/name.jpg`.
Aim for 300–600 words: the brief, the idea, how it was made, what we learned, credits.
