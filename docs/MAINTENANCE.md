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

## Languages and workshops

English is the default. Change the English text in index.html and look up its data-i18n key in translations.js. Edit both de and pt-BR. English comments in that file are search hints only. Repeated keys share translations. Assign a new unique key for new text, including copied team biographies and publication summaries. For example, use <p data-i18n="report">Final report</p> and add this entry inside titanTranslations:

    "report": {"de": "Abschlussbericht", "pt-BR": "Relatório final"},

Use data-i18n only on elements containing plain text. Wrap text in a span when the parent contains links or images. Use data-i18n-aria-label for accessible labels, data-i18n-alt for image descriptions and data-i18n-content for the meta description. Keep names, publication titles and original files unchanged. Menu and close labels live in menuLabels in script.js.

Each article in .events holds one workshop. Check dates against the host's records, update the time element and the download link and verify the month on the downloaded PDF. The July flyer is Flyer_tensor_modeling.pdf, September is Flyer_Tensor_Modeling_UNB_2026_EN.pdf and October is TITAN26_Workshop_Flyer_26-27_Oct_2026.pdf.

Test all languages on desktop and phone. Switch while filtering presentations and check the selection after reloading. The language is stored locally as titan26.language. Test a new private session for the English default. Check approved funding wording with the project manager before release.
