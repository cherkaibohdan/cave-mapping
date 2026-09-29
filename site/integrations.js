(() => {
  'use strict';
  const config = window.CAVE_MAPPING_CONFIG || {};
  let mailchimp;
  try {
    const action = String(config.mailchimpAction || '').trim().replace(/&amp;/g, '&');
    const url = new URL(action.startsWith('//') ? `https:${action}` : action);
    if (url.protocol === 'https:' && /^(?:[a-z0-9-]+\.)+list-manage\.com$/i.test(url.hostname)
        && url.pathname === '/subscribe/post' && !url.username && !url.password
        && /^[a-f0-9]+$/i.test(url.searchParams.get('u') || '')
        && /^[a-f0-9]+$/i.test(url.searchParams.get('id') || '')) mailchimp = url;
  } catch (_) { /* Signup stays hidden until a real audience is configured. */ }
  const form = document.getElementById('signup-form');
  if (mailchimp && form) {
    form.action = mailchimp.href;
    document.getElementById('signup-honeypot').name = `b_${mailchimp.searchParams.get('u')}_${mailchimp.searchParams.get('id')}`;
    document.getElementById('updates').hidden = false;
  }
  const signupStatus = document.getElementById('signup-status');
  if (signupStatus) signupStatus.textContent = mailchimp
    ? 'Email signup is enabled. Your address is sent directly to Mailchimp only when you submit the signup form.'
    : 'Email signup is not enabled. This website currently does not collect email addresses.';

  const id = config.googleAnalyticsId || '';
  const validId = /^G-[A-Z0-9]{6,20}$/.test(id);
  const analyticsStatus = document.getElementById('analytics-status');
  if (analyticsStatus) analyticsStatus.textContent = validId
    ? 'Optional Google Analytics is available. It loads only after you choose Allow analytics.'
    : 'Google Analytics is not enabled. No Google Analytics tag is loaded.';
  if (!validId) return;

  const storageKey = 'cave-mapping-analytics-choice-v1';
  const banner = document.getElementById('analytics-choice');
  const settings = document.getElementById('analytics-settings');
  if (!banner || !settings) return;
  let loaded = false;
  let choice;
  try { choice = localStorage.getItem(storageKey); } catch (_) { /* Device preference is optional. */ }
  const cleanUrl = value => {
    try { const url = new URL(value); return url.origin + url.pathname; } catch (_) { return ''; }
  };
  function enable() {
    window[`ga-disable-${id}`] = false;
    if (loaded) {
      window.gtag('consent', 'update', {analytics_storage: 'granted'});
      return;
    }
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', {
      analytics_storage: 'granted', ad_storage: 'denied',
      ad_user_data: 'denied', ad_personalization: 'denied'
    });
    window.gtag('js', new Date());
    window.gtag('config', id, {
      send_page_view: false,
      cookie_prefix: 'cavemap',
      cookie_domain: window.location.hostname,
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      page_location: cleanUrl(window.location.href),
      page_referrer: cleanUrl(document.referrer)
    });
    window.gtag('event', 'page_view', {
      page_title: document.title,
      page_location: cleanUrl(window.location.href),
      page_referrer: cleanUrl(document.referrer)
    });
    const script = document.createElement('script');
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(id)}`;
    document.head.appendChild(script);
  }
  function disable() {
    window[`ga-disable-${id}`] = true;
    if (loaded) window.gtag('consent', 'update', {analytics_storage: 'denied'});
    for (const part of document.cookie.split(';')) {
      const name = part.split('=')[0].trim();
      if (!/^cavemap_ga(?:_|$)/.test(name)) continue;
      const expiry = `${name}=; Max-Age=0; Path=/; SameSite=Lax`;
      document.cookie = expiry;
      document.cookie = `${expiry}; Domain=${window.location.hostname}`;
    }
  }
  function choose(value) {
    choice = value;
    try { localStorage.setItem(storageKey, value); } catch (_) { /* Keep the current-page choice. */ }
    if (value === 'granted') enable(); else disable();
    banner.hidden = true;
  }
  document.getElementById('analytics-accept').addEventListener('click', () => choose('granted'));
  document.getElementById('analytics-decline').addEventListener('click', () => choose('denied'));
  settings.hidden = false;
  settings.addEventListener('click', () => {
    banner.hidden = false;
    document.getElementById('analytics-decline').focus();
  });
  window.addEventListener('storage', event => {
    if (event.key !== storageKey && event.key !== null) return;
    choice = event.key === null ? null : event.newValue;
    if (choice === 'granted') enable(); else disable();
    banner.hidden = choice === 'granted' || choice === 'denied';
  });
  banner.hidden = choice === 'granted' || choice === 'denied';
  if (choice === 'granted') enable(); else disable();
})();
