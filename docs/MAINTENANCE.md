# TITAN’26 website maintenance

The website and course materials live in https://github.com/HSHL-DAAD/titan26.
The intended public address is https://hshl-daad.github.io/titan26/.
Use individual GitHub accounts. Kevin should confirm access to repository Settings and Pages.

## Editing the site

1. Open a Codespace for the repository. Start a working branch from the latest main for each future update.
2. Edit index.html for text, workshop details, links, partners and funding. Use style.css for layout and script.js for the menu, filters and illustration.
3. Put flyers in materials/flyers and lectures in materials/presentations/brazil or germany. Copy a lecture block in index.html and change its country, presenter, title, page count, BOTH links and accessible download label. Update the lecture count in the results section.
4. Use paths relative to index.html with matching capitalization. Store approved logos in assets/logos. Keep their proportions and check the funding acknowledgement.
5. Keep the exercise ZIP and expanded version synchronized. Check all answers, editable documents and archive contents for release approval before pushing any branch to the public repository. If answers must be withheld, prepare a student-only ZIP and update the extracted files, README and page links together.
6. Put approved reports in results/ and link them at the comment in the results section. Distinguish project outcomes from simulation examples.

## Preview and publish

- Open index.html with Live Server. Keep the preview port private. At phone and desktop widths check the menu, contrast, all six logos, funding wording, and section links.
- Check Brazil (one lecture), Germany (five) and All lectures (six). Open all three flyers. Try the PDF downloads, ZIP, scripts, graphs and CSV links. Check keyboard navigation and the external institutional links.
- Review git status. Stage only approved files, commit and push the working branch. Open a pull request to main, review it and merge when approved.
- For initial setup select Settings > Pages > Deploy from a branch, main, /(root), then Save. Check the deployment in Actions and visit the public address. Repeat the download checks in a signed-out browser.
- For corrections edit on a new branch or revert the relevant pull request. Never publish credentials, internal correspondence or unapproved materials.

## Publications, team and partners

- In index.html, find id="publications". Copy the whole article with class="paper" inside that section. Replace its status, title, author list, journal details, summary and DOI. Check against the publisher record. Use only confirmed statuses and public metadata. The 2024 V2X review is background reading. Keep project outputs under id="results" unless a new publications category is agreed.
- Find id="team" and copy a single article in the members grid. Update the institution, country, name, position and contribution. Verify the biography with the contributor. Edit the contact links below the grid if necessary.
- Institution logos and links are in id="partners". Funding logos remain in the funding section. Preview all changes on both narrow and wide screens.
