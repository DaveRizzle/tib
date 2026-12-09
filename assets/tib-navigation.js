/** Progressive enhancement for the existing static navigation disclosure.
 * Existing click handlers own the .open state; this adapter synchronizes its
 * semantics and adds keyboard, focus-leave, outside-click and resize behavior.
 */
(() => {
  const toggle = document.getElementById('navToggle');
  const links = document.getElementById('navLinks');
  const header = toggle?.closest('header');
  if (!toggle || !links || !header) return;
  const mobile = matchMedia('(max-width: 1200px)');
  toggle.setAttribute('aria-controls', links.id);
  links.setAttribute('aria-label', 'Main navigation');
  function sync() {
    const open = mobile.matches && links.classList.contains('open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    links.inert = mobile.matches && !open;
  }
  function close(returnFocus = false) {
    if (returnFocus) toggle.focus();
    links.classList.remove('open');
    sync();
  }
  new MutationObserver(sync).observe(links, { attributes: true, attributeFilter: ['class'] });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && mobile.matches && links.classList.contains('open')) close(true);
  });
  document.addEventListener('click', event => {
    if (!header.contains(event.target)) close();
  });
  header.addEventListener('focusout', event => {
    if (event.relatedTarget && !header.contains(event.relatedTarget)) close();
  });
  mobile.addEventListener('change', () => {
    const focusWillHide = mobile.matches && links.contains(document.activeElement);
    close(focusWillHide);
  });
  header.classList.add('nav-ready');
  sync();
})();
