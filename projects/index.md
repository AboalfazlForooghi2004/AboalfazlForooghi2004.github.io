---
layout: page
title: "Projects"
description: "Selected engineering case studies, public software, research artifacts and networking labs."
permalink: /projects/
---

<div class="project-page portfolio-catalog">
  <p class="portfolio-kicker">ENGINEERING WORK</p>
  <h1 class="portfolio-page-title">Projects &amp; experiments.</h1>
  <p class="portfolio-muted">Selected work with documented scope and limitations. The complete, current list of public repositories lives on GitHub.</p>
  <div class="portfolio-actions"><a href="https://github.com/AboalfazlForooghi2004?tab=repositories&amp;sort=updated" class="btn btn--primary">Browse latest repositories ↗</a></div>
  <section class="portfolio-subsection" aria-labelledby="public-work-title">
    <h2 id="public-work-title">Selected public work</h2>
    <div class="portfolio-links">
      {% for project in site.data.projects.public_work %}
      <a href="{{ project.repo_url | escape }}"><div><span class="portfolio-label">{{ project.area | escape }}</span><h3>{{ project.title | escape }}</h3><p>{{ project.description | escape }}</p></div><span aria-hidden="true">↗</span></a>
      {% endfor %}
    </div>
  </section>
  <section class="portfolio-subsection" aria-labelledby="cases-title">
    <h2 id="cases-title">Case studies</h2>
    <div class="projects-grid">
      {% for project in site.data.projects.featured %}
      {% include project-card.html project=project type="featured" %}
      {% endfor %}
    </div>
  </section>
  <section class="portfolio-subsection" aria-labelledby="labs-title">
    <h2 id="labs-title">Technical labs</h2>
    <div class="labs-grid">
      {% for project in site.data.projects.labs %}
      {% include project-card.html project=project type="labs" %}
      {% endfor %}
    </div>
  </section>
</div>
