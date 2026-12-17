---
title: P&P References
description: A standalone reference manager for Org mode and any editor that supports BibLaTeX. Your references stay in plain-text .bib files. No proprietary format.
---

<section class="pp-notebook-closing">
  <img src="/assets/references-icon.png" alt="">
  <div>
    <p class="pp-kicker">P&amp;P References · In development</p>
    <h1>Your bibliography stays in your .bib file.</h1>
    <p>P&amp;P References is a standalone app. Manage your entire library in the app, then write in Org mode or any editor that supports BibLaTeX. Every citation stays in your plain-text <strong>.bib file</strong>. No proprietary format or export step.</p>
    <div class="pp-platforms" aria-label="Platforms and development status"><span>iOS</span><span>Android</span><span>Emacs</span><span>Chrome extension</span></div>
    <nav class="pp-notebook-quicklinks" aria-label="Explore P&amp;P References">
      <a href="#example"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 9h18M10 9v11"/></svg><span>Try an example</span></a>
      <a href="#feature-list"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/></svg><span>List of features</span></a>
      <a href="/references/guide/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1Zm0 0v15"/></svg><span>Guide</span></a>
    </nav>
  </div>
</section>

<section class="pp-example" id="example">
  <div>
    <p class="pp-kicker">Inside a research library</p>
    <h2>What goes into your bibliography?</h2>
    <p>Switch to BibLaTeX to see the raw entry in your .bib file. Tags, priorities, and reading progress live in separate plain-text files, so organizing your reading list leaves the citation unchanged.</p>
  </div>
  <fieldset class="pp-example__card">
    <legend>Example · Choose a view</legend>
    <label><input type="radio" name="references-view" value="preview" checked><span>Library</span></label>
    <label><input type="radio" name="references-view" value="source"><span>BibLaTeX</span></label>
    <div class="pp-example__preview">
      <strong>Who Speaks at Town Meetings?</strong>
      <div><b>Author</b><span>Maya Ortiz · 2025</span></div>
      <div><b>Key</b><span>ortiz2025</span></div>
      <div><b>Tag</b><span>Local government › Participation</span></div>
      <div><b>Reading</b><span>TODO · Priority A</span></div>
    </div>
    <pre class="pp-example__source">@article{ortiz2025,
  author = {Ortiz, Maya},
  title  = {Who Speaks at Town Meetings?},
  journaltitle = {Civic Life Review},
  year   = {2025}
}</pre>
  </fieldset>
</section>

<section id="feature-list" class="pp-feature-summary" aria-labelledby="feature-summary-heading">
  <h2 id="feature-summary-heading">From a saved article to a citation</h2>
  <ul class="pp-feature-summary__list">
    <li>Share a link or PDF from your phone</li>
    <li>Save references straight to your .bib file with the Chrome extension</li>
    <li>Browse nested tags and search as you type</li>
    <li>Track reading status, priorities, and dates</li>
    <li>Open attached PDFs and Org notes</li>
    <li>Use the same Dropbox library on mobile and in Emacs</li>
  </ul>
</section>

<section class="pp-highlight-theme">
  <div class="pp-highlight-theme__heading">
    <h2>From a browser tab to a footnote</h2>
  </div>
  <div class="pp-notebook-feature-grid">
    <article>
      <span>01</span>
      <h3>Save the paper</h3>
      <p>Open the Chrome extension on an article page. Check the author, title, and citation key, then confirm to add the entry to your .bib file.</p>
    </article>
    <article>
      <span>02</span>
      <h3>Choose what to read</h3>
      <p>Open a project tag to include papers under its subtags. Filter by reading status and give the next paper a priority.</p>
    </article>
    <article>
      <span>03</span>
      <h3>Read and annotate</h3>
      <p>Open the attachment in <a href="/pdf-reader/">P&amp;P PDF Reader</a>. Your annotations sync back to the same PDF in Dropbox. Keep longer reflections in an Org note.</p>
    </article>
    <article>
      <span>04</span>
      <h3>Cite as you write</h3>
      <p>In the Emacs reference list, press <kbd>y</kbd> to copy the citation key or <kbd>Y</kbd> for a formatted citation.</p>
    </article>
  </div>
</section>

<section class="pp-notebook-footer">
  <div>
    <p class="pp-kicker">Getting started</p>
    <h2>Start with your own .bib file.</h2>
  </div>
  <div>
    <p>Choose where your bibliography, PDFs, notes, and metadata live in Dropbox. The guide walks through the first paper you save, read, and cite.</p>
    <a class="md-button pp-outline-button" href="/references/guide/">Open the References guide</a>
  </div>
</section>

<nav class="pp-support-links" aria-label="Support and policies">
  <div class="pp-support-links__grid">
    <a href="/contact/">Contact Us <span aria-hidden="true">↗</span></a>
    <a href="/privacy-policy/">Privacy Policy <span aria-hidden="true">↗</span></a>
    <a href="/terms-of-use/">Terms of Use <span aria-hidden="true">↗</span></a>
  </div>
</nav>
