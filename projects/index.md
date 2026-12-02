---
layout: page
title: "Projects"
description: "Selected engineering case studies, public software, research artifacts and networking labs."
permalink: /projects/
---

<div class="project-page portfolio-catalog" data-filter-root>
  <p class="portfolio-kicker">ENGINEERING WORK</p>
  <h1 class="portfolio-page-title">Projects &amp; experiments.</h1>
  <p class="portfolio-muted">Selected work with documented scope and limitations. Public repositories are refreshed from GitHub automatically; case studies remain curated.</p>
  <div class="portfolio-actions"><a href="https://github.com/AboalfazlForooghi2004?tab=repositories&amp;sort=updated" class="btn btn--primary">Browse latest repositories ↗</a></div>
  <div class="filter-panel" data-filter-controls hidden>
    <div><label for="projectSearch">Search projects</label><input id="projectSearch" data-filter-search type="search" placeholder="Try Linux, eBPF, automation…"></div>
    <div><label for="projectType">Type</label><select id="projectType" data-filter-type><option value="all">All work</option><option value="repository">Public repositories</option><option value="selected">Selected work</option><option value="case-study">Case studies</option><option value="lab">Labs</option></select></div>
    <button class="btn btn--ghost filter-reset" data-filter-reset type="button">Reset</button>
    <p data-filter-count role="status" class="filter-count"></p>
  </div>
  <p data-filter-empty hidden class="card">No matching projects. Try another search or reset the filters.</p>
  <section class="portfolio-subsection" aria-labelledby="public-work-title" data-filter-group="selected">
    <h2 id="public-work-title">Selected public work</h2>
    <div class="repository-grid">
      {% for project in site.data.projects.public_work %}
      <a class="repository-card" data-filter-item href="{{ project.repo_url | escape }}"><div><span class="portfolio-label">{{ project.area | escape }}</span><h3>{{ project.title | escape }}</h3><p>{{ project.description | escape }}</p></div><span aria-hidden="true">↗</span></a>
      {% endfor %}
    </div>
  </section>
  {% if site.data.github_activity.repositories.size > 0 %}
  <section class="portfolio-subsection" aria-labelledby="github-repositories" data-filter-group="repository">
    <h2 id="github-repositories">All public repositories ({{ site.data.github_activity.repositories.size }})</h2>
    {% include github-sync-note.html %}
    <div class="repository-grid">
      {% for repo in site.data.github_activity.repositories %}
      {% include github-repo-card.html repo=repo %}
      {% endfor %}
    </div>
  </section>
  {% endif %}
  <section class="portfolio-subsection" aria-labelledby="cases-title" data-filter-group="case-study">
    <h2 id="cases-title">Case studies</h2>
    <div class="projects-grid">
      {% for project in site.data.projects.featured %}
      {% include project-card.html project=project type="featured" %}
      {% endfor %}
    </div>
  </section>
  <section class="portfolio-subsection" aria-labelledby="labs-title" data-filter-group="lab">
    <h2 id="labs-title">Technical labs</h2>
    <div class="labs-grid">
      {% for project in site.data.projects.labs %}
      {% include project-card.html project=project type="labs" %}
      {% endfor %}
    </div>
  </section>
</div>
