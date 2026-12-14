(() => {
  const main = document.querySelector('main#main');
  const nav = document.querySelector('.site-nav');
  const brand = document.querySelector('.brand');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (!main || !nav || !brand || !window.fetch || !window.history.pushState) return;

  let activeRequest;
  let displayedPage = location.pathname + location.search;
  history.scrollRestoration = 'manual';

  function saveScrollPosition() {
    history.replaceState({ ...history.state, scrollY: window.scrollY }, '', location.href);
  }

  function scrollToDestination(url, savedY) {
    const id = url.hash ? decodeURIComponent(url.hash.slice(1)) : '';
    const target = id && document.getElementById(id);
    if (target) {
      target.scrollIntoView();
    } else {
      window.scrollTo(0, savedY ?? 0);
    }
  }

  async function navigate(url, { pop = false, scrollY = 0 } = {}) {
    activeRequest?.abort();
    const controller = new AbortController();
    activeRequest = controller;

    try {
      const response = await fetch(url.href, { signal: controller.signal });
      if (!response.ok || new URL(response.url).origin !== location.origin) {
        throw new Error('Page unavailable');
      }
      const html = await response.text();
      if (controller.signal.aborted) return;
      const page = new DOMParser().parseFromString(html, 'text/html');
      const nextMain = page.querySelector('main#main');
      const nextNav = page.querySelector('.site-nav');
      const nextBrand = page.querySelector('.brand');
      if (!nextMain || !nextNav || !nextBrand) throw new Error('Page layout unavailable');
      const finalUrl = new URL(response.url);
      finalUrl.hash = url.hash;
      if (!pop) saveScrollPosition();

      const updatePage = () => {
        if (!pop) history.pushState({ scrollY: 0 }, '', finalUrl);
        main.innerHTML = nextMain.innerHTML;
        nav.innerHTML = nextNav.innerHTML;
        brand.href = new URL(nextBrand.getAttribute('href'), finalUrl).href;
        document.title = page.title;
        const description = page.querySelector('meta[name="description"]');
        const currentDescription = document.querySelector('meta[name="description"]');
        if (description && currentDescription) currentDescription.content = description.content;
        displayedPage = location.pathname + location.search;
        main.setAttribute('tabindex', '-1');
        main.focus({ preventScroll: true });
        scrollToDestination(finalUrl, pop ? scrollY : 0);
      };

      updatePage();
      if (!reducedMotion.matches) {
        main.classList.remove('page-enter');
        void main.offsetWidth;
        main.classList.add('page-enter');
      }
    } catch (error) {
      if (error.name !== 'AbortError') location.assign(url.href);
    }
  }

  document.addEventListener('click', (event) => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest('a[href]');
    if (!link || link.hasAttribute('download') || (link.target && link.target !== '_self')) return;
    const url = new URL(link.href, location.href);
    if (url.origin !== location.origin || !['http:', 'https:'].includes(url.protocol)) return;
    if (url.pathname === location.pathname && url.search === location.search) return;
    event.preventDefault();
    navigate(url);
  });

  window.addEventListener('popstate', (event) => {
    const url = new URL(location.href);
    if (url.pathname + url.search === displayedPage) {
      scrollToDestination(url, event.state?.scrollY);
      return;
    }
    navigate(url, { pop: true, scrollY: event.state?.scrollY ?? 0 });
  });
})();
