// Light or dark follows the system (index.html applies it before first paint). ?theme=dark forces it.
const media = typeof window !== 'undefined' ? window.matchMedia('(prefers-color-scheme: dark)') : null;

export function resolvedTheme() {
  return document.documentElement.classList.contains('dark') ? 'dark' : 'light';
}

media?.addEventListener('change', () => {
  if (new URLSearchParams(location.search).get('theme')) return;
  document.documentElement.classList.toggle('dark', media.matches);
  window.dispatchEvent(new Event('themechange'));
});
