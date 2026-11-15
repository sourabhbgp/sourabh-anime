// Dark (the screening room) is the default; the light look is a menu choice kept in this browser.
export const isLight = () => !document.documentElement.classList.contains('dark');

export function setLight(light) {
  document.documentElement.classList.toggle('dark', !light);
  try {
    localStorage.setItem('studio.look', light ? 'light' : 'dark');
  } catch {
    /* private window: the choice lasts this page only */
  }
}
