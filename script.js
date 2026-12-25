'use strict';

/* ── THEME ─────────────────────────────────────────── */
const stored = localStorage.getItem('zovo-theme');
if (stored === 'light') document.documentElement.classList.add('light-init');

document.addEventListener('DOMContentLoaded', () => {
  const body = document.body;
  if (localStorage.getItem('zovo-theme') === 'light') body.classList.add('light');

  const toggle = document.getElementById('themeToggle');
  toggle?.addEventListener('click', () => {
    body.classList.toggle('light');
    localStorage.setItem('zovo-theme', body.classList.contains('light') ? 'light' : 'dark');
  });

  /* ── NAVBAR SCROLL ──────────────────────────────── */
  const nav = document.querySelector('.nav');
  const onScroll = () => nav?.classList.toggle('scrolled', window.scrollY > 20);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ── MOBILE DRAWER ──────────────────────────────── */
  const hamburger = document.getElementById('hamburger');
  const drawer    = document.getElementById('drawer');
  const overlay   = document.getElementById('overlay');
  const drawerX   = document.getElementById('drawerX');

  const openDrawer  = () => { drawer?.classList.add('open'); overlay?.classList.add('open'); hamburger?.classList.add('open'); body.style.overflow = 'hidden'; };
  const closeDrawer = () => { drawer?.classList.remove('open'); overlay?.classList.remove('open'); hamburger?.classList.remove('open'); body.style.overflow = ''; };

  hamburger?.addEventListener('click', openDrawer);
  drawerX?.addEventListener('click', closeDrawer);
  overlay?.addEventListener('click', closeDrawer);

  /* ── DESKTOP DROPDOWN ───────────────────────────── */
  document.querySelectorAll('.nav-drop > .nav-a').forEach(btn => {
    btn.addEventListener('click', e => {
      e.stopPropagation();
      btn.closest('.nav-drop').classList.toggle('open');
    });
  });
  document.addEventListener('click', () => {
    document.querySelectorAll('.nav-drop').forEach(d => d.classList.remove('open'));
  });

  /* ── ESCAPE ─────────────────────────────────────── */
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    closeDrawer();
    document.querySelectorAll('.nav-drop').forEach(d => d.classList.remove('open'));
  });

  /* ── FAQ ─────────────────────────────────────────── */
  document.querySelectorAll('.faq-q').forEach(q => {
    q.addEventListener('click', () => {
      const item = q.closest('.faq-item');
      const isOpen = item.classList.contains('open');
      document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
      if (!isOpen) item.classList.add('open');
    });
  });

  /* ── SCROLL REVEAL ──────────────────────────────── */
  const io = new IntersectionObserver(entries => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        const delay = e.target.dataset.delay || 0;
        setTimeout(() => e.target.classList.add('in'), +delay);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('.reveal').forEach((el, i) => {
    el.dataset.delay = (i % 4) * 90;
    io.observe(el);
  });

  /* ── ACTIVE PAGE LINK ───────────────────────────── */
  const pg = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('[data-page]').forEach(a => {
    if (a.dataset.page === pg) a.classList.add('active');
  });

  /* ── CONTACT FORM ───────────────────────────────── */
  const form = document.getElementById('contactForm');
  form?.addEventListener('submit', e => {
    e.preventDefault();
    const btn = form.querySelector('.form-btn');
    const orig = btn.textContent;
    btn.textContent = 'Message envoyé ✓';
    btn.style.background = 'var(--green3)';
    setTimeout(() => { btn.textContent = orig; btn.style.background = ''; }, 3500);
  });

  /* ── HERO PARALLAX (subtle) ─────────────────────── */
  const orbs = document.querySelectorAll('.orb');
  if (orbs.length) {
    window.addEventListener('mousemove', e => {
      const x = (e.clientX / window.innerWidth - .5) * 30;
      const y = (e.clientY / window.innerHeight - .5) * 20;
      orbs.forEach((o, i) => {
        const factor = (i + 1) * .4;
        o.style.transform = `translate(${x * factor}px, ${y * factor}px)`;
      });
    }, { passive: true });
  }

  /* ── SMOOTH COUNT UP ────────────────────────────── */
  document.querySelectorAll('[data-count]').forEach(el => {
    const io2 = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const target = +el.dataset.count;
        const suffix = el.dataset.suffix || '';
        const dur = 1600;
        const start = performance.now();
        const tick = now => {
          const p = Math.min((now - start) / dur, 1);
          const ease = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(target * ease) + suffix;
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
        io2.unobserve(el);
      });
    }, { threshold: .5 });
    io2.observe(el);
  });

  /* ── GOOGLE ANALYTICS (GTAG) ────────────────────── */
  const GA_MEASUREMENT_ID = 'G-NT5BWKNF5C';
  const AW_MEASUREMENT_ID = 'AW-18173126488'; // As seen in index.html

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function(){window.dataLayer.push(arguments);}

  const loadGoogleAnalytics = () => {
    if (document.getElementById('ga-script')) return; // Already loaded
    
    // Create and inject the GA script dynamically
    const script = document.createElement('script');
    script.id = 'ga-script';
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${GA_MEASUREMENT_ID}`;
    document.head.appendChild(script);

    // Initialize GA configuration
    window.gtag('js', new Date());
    window.gtag('config', GA_MEASUREMENT_ID);
    window.gtag('config', AW_MEASUREMENT_ID);
    
    console.log("✅ Google Analytics & Ads activated.");
  };

  /* ── TRACKING: WhatsApp & phone clicks ── */
  document.addEventListener('click', function (e) {
    const a = e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    let name = null;
    if (/wa\.me|whatsapp\.com/i.test(href)) name = 'whatsapp_click';
    else if (href.indexOf('tel:') === 0) name = 'phone_click';
    if (!name) return;
    const sec = a.closest('section[id], header, footer, nav');
    window.gtag('event', name, {
      page_path: location.pathname,
      link_section: sec ? (sec.id || sec.tagName.toLowerCase()) : 'other',
      transport_type: 'beacon'
    });
    window.gtag('event', 'conversion', {
      send_to: 'AW-18173126488/YVyLCLCtrbEcENjOz9lD'
    });
  });

  /* ── COOKIE CONSENT BANNER ──────────────────────── */
  const cookieStatus = localStorage.getItem('zovo-cookie-consent');
  
  // 1. If cookies were already accepted in a previous session, load GA directly
  if (cookieStatus === 'accepted') {
    loadGoogleAnalytics();
  }

  // 2. If the user hasn't made a choice yet, show the banner
  if (!cookieStatus) {
    const banner = document.createElement('div');
    banner.id = 'cookieBanner';
    banner.className = 'cookie-banner';
    banner.innerHTML = `
      <div class="cookie-content">
        <div class="cookie-title">🍪 Respect de votre vie privée</div>
        <div class="cookie-text">Nous utilisons des cookies pour améliorer votre expérience, analyser notre trafic et vous proposer des offres personnalisées. En continuant, vous acceptez notre <a href="privacy.html" style="color: var(--green); text-decoration: underline;">Politique de confidentialité</a>.</div>
      </div>
      <div class="cookie-btns">
        <button class="cookie-btn decline" id="cookieDecline">Refuser</button>
        <button class="cookie-btn accept" id="cookieAccept">Accepter</button>
      </div>
    `;
    document.body.appendChild(banner);

    // Show banner immediately (without delay for better visibility)
    requestAnimationFrame(() => {
      banner.classList.add('show');
    });

    // Accept button handler
    const acceptBtn = document.getElementById('cookieAccept');
    acceptBtn?.addEventListener('click', () => {
      localStorage.setItem('zovo-cookie-consent', 'accepted');
      banner.classList.remove('show');
      setTimeout(() => banner.remove(), 500);
      
      // Load Google Analytics ONLY after the user clicks Accept!
      loadGoogleAnalytics();
    });

    // Decline button handler
    const declineBtn = document.getElementById('cookieDecline');
    declineBtn?.addEventListener('click', () => {
      localStorage.setItem('zovo-cookie-consent', 'declined');
      banner.classList.remove('show');
      setTimeout(() => banner.remove(), 500);
    });
  }
});
