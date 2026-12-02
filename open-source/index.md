---
layout: page
title: "Open Source"
description: "Public pull requests by Abolfazl Foroughi, upstream contributions and open-source infrastructure work."
permalink: /open-source/
---
<div class="project-page portfolio-catalog" data-filter-root>
  <p class="portfolio-kicker">OPEN SOURCE / CONTRIBUTIONS</p>
  <h1 class="portfolio-page-title">Build in the open.</h1>
  <p class="portfolio-muted">Public pull requests, including upstream contributions and work in my own repositories. Status and activity are refreshed automatically from GitHub.</p>
  <div class="portfolio-actions"><a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3AAboalfazlForooghi2004&amp;type=pullrequests" class="btn btn--primary">All public pull requests ↗</a></div>
  {% include github-sync-note.html %}
  {% if site.data.github_activity.pull_requests.size > 0 %}
  <div class="filter-panel" data-filter-controls hidden>
    <div><label for="prSearch">Search contributions</label><input id="prSearch" data-filter-search type="search" placeholder="Repository, title or status…"></div>
    <div><label for="prType">Contribution type</label><select id="prType" data-filter-type><option value="all">All pull requests</option><option value="upstream">Upstream</option><option value="own">Own repositories</option></select></div>
    <button class="btn btn--ghost filter-reset" data-filter-reset type="button">Reset</button>
    <p data-filter-count role="status" class="filter-count"></p>
  </div>
  <p data-filter-empty hidden class="card">No matching pull requests.</p>
  {% assign upstream = site.data.github_activity.pull_requests | where: "upstream", true %}
  {% assign own = site.data.github_activity.pull_requests | where: "upstream", false %}
  {% if upstream.size > 0 %}
  <section class="portfolio-subsection" data-filter-group="upstream" aria-labelledby="upstream-title">
    <h2 id="upstream-title">Upstream contributions ({{ upstream.size }})</h2>
    <div class="repository-grid">{% for pr in upstream %}{% include github-pr-card.html pr=pr %}{% endfor %}</div>
  </section>
  {% endif %}
  {% if own.size > 0 %}
  <section class="portfolio-subsection" data-filter-group="own" aria-labelledby="own-title">
    <h2 id="own-title">Own repositories ({{ own.size }})</h2>
    <div class="repository-grid">{% for pr in own %}{% include github-pr-card.html pr=pr %}{% endfor %}</div>
  </section>
  {% endif %}
  {% if site.data.github_activity.pull_request_search_limit %}<p class="github-sync-note">Showing the most recently updated 1,000 search results. Visit GitHub for older activity.</p>{% endif %}
  {% else %}
  <section class="portfolio-subsection"><h2>Selected contribution</h2><div class="repository-grid"><a class="repository-card" href="https://github.com/FRRouting/frr/pull/23650"><div><h3>FRRouting</h3><p>Documentation improvement; see the original pull request on GitHub.</p></div><span aria-hidden="true">↗</span></a></div></section>
  {% endif %}
</div>