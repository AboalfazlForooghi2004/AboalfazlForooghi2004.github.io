---
layout: home
title: "Abolfazl Foroughi — Network & Systems Engineer"
description: "Abolfazl Foroughi — network engineering, Linux datapaths, programmable infrastructure, and automation."
permalink: /
---

<div class="portfolio-home">
  <section class="portfolio-hero" aria-labelledby="intro-title">
    <div class="container portfolio-hero__grid">
      <div>
        <p class="portfolio-kicker">NETWORK &amp; SYSTEMS ENGINEER</p>
        <h1 id="intro-title">Abolfazl<br>Foroughi<span class="portfolio-accent">.</span></h1>
        <p class="identity-fa" lang="fa" dir="rtl">ابوالفضل فروغی</p>
        <p class="portfolio-lead">I build and study network infrastructure, from Linux packet paths to programmable cloud and Kubernetes networks.</p>
        <p class="portfolio-muted">Interested in how packets move, how policies are enforced, and how we can verify what a system actually does.</p>
        <div class="portfolio-actions">
          <a href="{{ '/projects/' | relative_url }}" class="btn btn--primary">Explore my work</a>
          <a href="https://github.com/AboalfazlForooghi2004?tab=repositories&amp;sort=updated" class="btn btn--ghost">GitHub repositories ↗</a>
        </div>
      </div>
      <figure class="portfolio-portrait">
        <img src="{{ '/assets/images/abolfazl-hero.webp' | relative_url }}" width="900" height="1125" alt="Abolfazl Foroughi" fetchpriority="high" decoding="async">
        <figcaption><span>LINUX / NETWORKING / AUTOMATION</span><span>AF</span></figcaption>
      </figure>
    </div>
    <div class="container"><nav class="jump-links home-jumps" aria-label="On this page"><a href="#expertise">Expertise</a><a href="#projects">Work</a><a href="#approach">Approach</a><a href="#articles">Writing</a><a href="#contact">Contact</a></nav></div>
  </section>

  <section class="portfolio-section" id="expertise" aria-labelledby="focus-title">
    <div class="container">
      <p class="portfolio-kicker">01 / FOCUS</p>
      <h2 id="focus-title">Engineering across layers.</h2><p class="portfolio-muted">From the control plane to the data plane, with automation and evidence at every layer.</p>
      <div class="portfolio-focus">
        <article><span>01</span><h3>Network systems</h3><p>Routing, switching, Linux networking, VRFs, BGP, EVPN/VXLAN and packet-level troubleshooting.</p></article>
        <article><span>02</span><h3>Programmable infrastructure</h3><p>SDN, network virtualization, cloud networking, Kubernetes and eBPF datapaths.</p></article>
        <article><span>03</span><h3>Automation &amp; reliability</h3><p>Python, Go, Bash, infrastructure as code, observability and policy verification.</p></article>
        <article><span>04</span><h3>Beyond the network</h3><p>Open-source systems, distributed infrastructure and applied AI experiments.</p></article>
      </div>
    </div>
  </section>

  <section class="portfolio-section" id="projects" aria-labelledby="work-title">
    <div class="container">
      <p class="portfolio-kicker">02 / WORK</p>
      <h2 id="work-title">Tools, experiments &amp; case studies.</h2>
      <p class="portfolio-muted portfolio-intro">I use projects to solve practical problems and understand infrastructure more deeply. The case studies explain the reasoning; GitHub is the up-to-date record of public work.</p>
      <div class="portfolio-links">
        <a href="{{ '/projects/' | relative_url }}"><div><h3>Selected engineering work</h3><p>Case studies, technical labs and public research artifacts.</p></div><span aria-hidden="true">→</span></a>
        <a href="https://github.com/AboalfazlForooghi2004?tab=repositories&amp;sort=updated"><div><h3>Latest public repositories</h3><p>Browse projects and experiments as they evolve.</p></div><span aria-hidden="true">↗</span></a>
        <a href="{{ '/open-source/' | relative_url }}"><div><h3>Open-source contributions</h3><p>Changes and contributions to the wider ecosystem.</p></div><span aria-hidden="true">→</span></a>
      </div>
      {% if site.data.github_activity.repositories.size > 0 %}
      <div class="portfolio-subsection"><h3>Recently updated repositories</h3>
        <div class="repository-grid">{% for repo in site.data.github_activity.repositories limit: 4 %}{% include github-repo-card.html repo=repo %}{% endfor %}</div>
        {% include github-sync-note.html %}
      </div>
      {% endif %}
    </div>
  </section>

  <section class="portfolio-section" id="approach" aria-labelledby="approach-title">
    <div class="container portfolio-method">
      <div>
        <p class="portfolio-kicker">03 / APPROACH</p>
        <h2 id="approach-title">Understand before changing.</h2>
        <p class="portfolio-muted">Evidence over assumptions. Explicit failure modes over hidden uncertainty. Changes that can be tested and reversed.</p>
      </div>
      <div class="portfolio-path">
        <p class="portfolio-kicker">ENGINEERING WORKFLOW</p>
        <ol>
          <li>Observe</li><li>Understand</li><li>Model</li><li>Validate</li><li>Operate</li>
        </ol>
        <blockquote>Where does the packet go, why does it go there, and how can we prove it?</blockquote>
      </div>
    </div>
  </section>

  <section class="portfolio-section" id="articles" aria-labelledby="writing-title">
    <div class="container">
      <p class="portfolio-kicker">04 / WRITING</p>
      <h2 id="writing-title">Technical notes.</h2>
      {% if site.posts.size > 0 %}
      <div class="articles-grid">
        {% for post in site.posts limit: 3 %}
        {% include article-card.html %}
        {% endfor %}
      </div>
      {% else %}
      <p class="portfolio-muted">No articles published here yet. In the meantime, explore the documented labs and repositories.</p>
      {% endif %}
      <div class="portfolio-actions"><a href="{{ '/blog/' | relative_url }}" class="btn btn--ghost">Visit the blog →</a></div>
    </div>
  </section>

  <section class="portfolio-section portfolio-contact" id="contact" aria-labelledby="contact-title">
    <div class="container">
      <p class="portfolio-kicker">05 / CONTACT</p>
      <h2 id="contact-title">Let's talk infrastructure.</h2>
      <p class="portfolio-muted">Open to technical discussions, open-source collaboration and engineering ideas.</p>
      <div class="portfolio-actions">
        <a href="mailto:ab.forooghi2004@gmail.com" class="btn btn--primary">Email me</a>
        <a href="https://www.linkedin.com/in/abolfazl-foroughi-85119a22a" class="btn btn--ghost">LinkedIn ↗</a>
        <a href="https://github.com/AboalfazlForooghi2004" class="btn btn--ghost">GitHub ↗</a>
        <a href="https://t.me/Abolfazl_forughi" class="btn btn--ghost">Telegram ↗</a>
      </div>
    </div>
  </section>
</div>
