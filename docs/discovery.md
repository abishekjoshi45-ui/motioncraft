# Publishing and discoverability

The README, example preview and GitHub Pages site use descriptive terms naturally. The recommended metadata is in `repository-metadata.json`. No search position, star count or adoption is promised.

1. Review source, license and example assets. Create a new public repository named `motioncraft` only after review; run `git init -b main`, `git add .`, `git commit -m "Initial release"`.
2. From this directory, authenticate `gh auth login` if necessary. Publish with `gh repo create abishekjoshi45-ui/motioncraft --public --source=. --remote=origin --push` if the name is available. Do not overwrite an existing repository.
3. Apply the metadata: `python scripts/publish_metadata.py --repo abishekjoshi45-ui/motioncraft` (requires GitHub CLI and admin access). Alternatively, paste the description and topics from the metadata file into GitHub's About settings.
4. Upload `docs/assets/social-preview.png` as the repository social preview in GitHub Settings > General, if desired. In GitHub Settings > Pages, choose Deploy from a branch, `main`, `/docs`. Wait for the deployment to actually succeed before advertising the homepage. If using a different owner/name or custom domain, edit the URLs in `docs/index.html`, `docs/sitemap.xml` and `repository-metadata.json` first.
5. Link to the published Pages site from the repository About section and from authentic tutorials and other relevant projects. Verify a URL-prefix Search Console property if you can control it; request indexing and submit `https://abishekjoshi45-ui.github.io/motioncraft/sitemap.xml`. Indexing and rankings are not guaranteed.
6. Release new versions with changelogs and real demos. Invite feedback in relevant communities without unsolicited promotion, keyword stuffing, fake stars or artificial contributions.

Official guidance: [GitHub topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) and [Google Search Essentials](https://developers.google.com/search/docs/essentials).
