# Contribute a paper

Edit [data/papers.json](data/papers.json) in a branch or fork and open a pull request. Each paper has one record. Use the final publication title and year where available. Search for the title, method name and preprint before adding a new record. For an accepted preprint, update its existing record.

| Field | What to enter |
|---|---|
| id | Stable citation key using letters, digits, hyphens or underscores |
| title, year, venue | Published title, numeric publication year and venue. Use arXiv for a verified preprint. |
| category | Surveys, Rigid motion, Articulated motion, Non-rigid motion, Hybrid motion, or Background and related work |
| sources | At least two distinct bibliographic or author sources that identify the work. Put the publication or primary record first. |
| pdf, project, code | Direct paper PDF, author project page and official implementation. Omit unavailable fields. |
| authors, method, topic | Optional author names, common method name and subject or representation |
| input, reference | For methods covered by the survey tables, use their capture label and reference design. C = canonical, F = frame-to-frame, K = keyframe, P = point trajectory, S = spacetime. Combine labels with a slash where applicable. |

Example records with real links are in [the catalog](data/papers.json). Cite evidence for new resource links in the PR description. Use a project page or a paper that links to the authors' implementation. For a source conflict, describe it in the PR and omit the disputed field.

Run `python3 scripts/catalog.py --validate` before submitting. To preview, run `python3 scripts/catalog.py` and open `index.html` directly. Reviewers can use `python3 scripts/catalog.py --check` after generating. Python requires only the standard library.

After a maintainer reviews and merges a PR into main, the catalog workflow rebuilds the README tables and standalone search page and commits changes to the generated files. For the hosted search page, select **Settings → Pages → Source → GitHub Actions** and enable Actions write access to repository contents for the generation job. Repository protection must allow this workflow to update the generated files; otherwise include the locally generated files in the reviewed PR. The downloadable HTML also works offline.

## Design references

The [Neural Fields in Visual Computing survey](https://doi.org/10.1111/cgf.14505) pairs its taxonomy with a [community paper database](https://neuralfields.cs.brown.edu/). Its search and filtering informed this explorer. [Awesome 3D Gaussian Splatting](https://github.com/MrNeRF/awesome-3D-gaussian-splatting) links the curated README to a searchable catalog. The [NeRF Survey bibliography](https://github.com/kyle-gao/NeRF-Survey) distinguishes paper, project and implementation links.
