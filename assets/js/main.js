/* ==========================================================================
   Portfolio Redesign — Main JavaScript
   Vanilla JS. No dependencies. No frameworks.
   ========================================================================== */

(function () {
  'use strict';

  /* --- Reduced motion check --- */
  var prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ========================================================================
     1. Mobile Navigation Toggle
     ======================================================================== */
  var navToggle = document.getElementById('navToggle');
  var navMenu = document.getElementById('navMenu');

  if (navToggle && navMenu) {
    navToggle.addEventListener('click', function () {
      var isActive = navMenu.classList.contains('nav__menu--active');

      if (isActive) {
        closeMobileMenu();
      } else {
        openMobileMenu();
      }
    });

    // Close on nav link click
    navMenu.querySelectorAll('.nav__link').forEach(function (link) {
      link.addEventListener('click', function () {
        if (navMenu.classList.contains('nav__menu--active')) {
          closeMobileMenu();
        }
      });
    });

    window.matchMedia('(min-width: 961px)').addEventListener('change', function (event) {
      if (event.matches && navMenu.classList.contains('nav__menu--active')) closeMobileMenu();
    });

    // Close on Escape key
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navMenu.classList.contains('nav__menu--active')) {
        closeMobileMenu();
        navToggle.focus();
      }
    });
  }

  function openMobileMenu() {
    navMenu.classList.add('nav__menu--active');
    navToggle.classList.add('nav__toggle--active');
    navToggle.setAttribute('aria-expanded', 'true');
    navToggle.setAttribute('aria-label', 'Close navigation menu');
  }

  function closeMobileMenu() {
    navMenu.classList.remove('nav__menu--active');
    navToggle.classList.remove('nav__toggle--active');
    navToggle.setAttribute('aria-expanded', 'false');
    navToggle.setAttribute('aria-label', 'Open navigation menu');
  }

  /* ========================================================================
     2. Smooth Scroll for Anchor Links
     ======================================================================== */
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      var targetId = this.getAttribute('href');
      if (targetId === '#') return;

      var target;
      try { target = document.getElementById(decodeURIComponent(targetId.slice(1))); }
      catch (error) { return; }
      if (!target) return;

      e.preventDefault();
      var header = document.querySelector('.header');
      var headerHeight = header ? header.offsetHeight : 64;
      var targetPosition = target.getBoundingClientRect().top + window.pageYOffset - headerHeight - 8;

      if (window.location.hash !== targetId) window.history.pushState(null, '', targetId);
      window.scrollTo({
        top: targetPosition,
        behavior: prefersReducedMotion ? 'auto' : 'smooth'
      });

      // Set focus for keyboard users
      var hadTabindex = target.hasAttribute('tabindex');
      if (!hadTabindex) target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
      target.addEventListener('blur', function () {
        if (!hadTabindex) target.removeAttribute('tabindex');
      }, { once: true });
    });
  });

  /* ========================================================================
     3. Scroll Reveal (IntersectionObserver — runs once per element)
     ======================================================================== */
  if (!prefersReducedMotion && 'IntersectionObserver' in window) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('reveal--visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -50px 0px' });

    document.querySelectorAll('.reveal').forEach(function (el) {
      revealObserver.observe(el);
    });
  } else {
    // If reduced motion or no IO support, show everything immediately
    document.querySelectorAll('.reveal').forEach(function (el) {
      el.classList.add('reveal--visible');
    });
  }

  /* ========================================================================
     4. Copy to Clipboard Utility
     ======================================================================== */
  var toast = document.getElementById('toast');
  var toastTimeout = null;

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('toast--visible');

    if (toastTimeout) clearTimeout(toastTimeout);
    toastTimeout = setTimeout(function () {
      toast.classList.remove('toast--visible');
    }, 2000);
  }

  function copyToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        showToast('Copied \u2713');
      }).catch(function () {
        fallbackCopy(text);
      });
    } else {
      fallbackCopy(text);
    }
  }

  function fallbackCopy(text) {
    var textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    try {
      var copied = document.execCommand('copy');
      showToast(copied ? 'Copied \u2713' : 'Copy failed');
    } catch (e) {
      showToast('Copy failed');
    }
    document.body.removeChild(textarea);
  }

  // Attach to all [data-copy] buttons (contact cards)
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      copyToClipboard(this.getAttribute('data-copy'));
    });
  });

  /* ========================================================================
     5. Code Block Copy Buttons (for blog articles)
     ======================================================================== */
  // Rouge nests .highlight containers (and sometimes a .highlight pre).
  // Enhance each actual pre only once, not every matching ancestor.
  document.querySelectorAll('.highlight pre, pre.highlight, .post__content pre, .case-content pre').forEach(function (pre) {
    if (pre.closest('.code-block')) return;

    var codeEl = pre.querySelector('code');
    var block = pre;
    // Keep Rouge's outer wrapper, including its language class, inside one card.
    while (block.parentElement &&
           block.parentElement.matches('.highlight, .highlighter-rouge') &&
           block.parentElement.querySelectorAll('pre').length === 1) {
      block = block.parentElement;
    }

    var language = '';
    var node = codeEl || pre;
    while (node) {
      var match = (node.getAttribute('class') || '').match(/(?:^|\s)language-([^\s]+)/);
      if (match) {
        language = match[1];
        break;
      }
      if (node === block) break;
      node = node.parentElement;
    }

    var wrapper = document.createElement('div');
    wrapper.className = 'code-block';
    var header = document.createElement('div');
    header.className = 'code-block__header';

    var langLabel = document.createElement('span');
    langLabel.className = 'code-block__language';
    langLabel.textContent = language || 'code';
    header.appendChild(langLabel);

    var copyBtn = document.createElement('button');
    copyBtn.type = 'button';
    copyBtn.className = 'code-block__copy';
    copyBtn.textContent = 'Copy';
    copyBtn.setAttribute('aria-label', 'Copy ' + (language || 'code') + ' to clipboard');
    header.appendChild(copyBtn);

    block.parentNode.insertBefore(wrapper, block);
    wrapper.appendChild(header);
    wrapper.appendChild(block);

    copyBtn.addEventListener('click', function () {
      // Read only the original code, never the card header or Copy label.
      copyToClipboard((codeEl || pre).textContent || '');
      copyBtn.classList.add('code-block__copy--copied');
      copyBtn.textContent = 'Copied';
      setTimeout(function () {
        copyBtn.classList.remove('code-block__copy--copied');
        copyBtn.textContent = 'Copy';
      }, 2000);
    });
  });

})();
