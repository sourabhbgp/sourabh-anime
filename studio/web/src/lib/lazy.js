// One IntersectionObserver for every picture box: a thumbnail is fetched only when its box is within about one
// screen of the view. Off-screen arrivals change data only; nothing is fetched until the box comes near.
export const NO_VIRTUAL = new URLSearchParams(location.search).has('novirtual');

const callbacks = new Map();
let io = null;

function observer() {
  if (io) return io;
  io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        const cb = callbacks.get(e.target);
        if (cb) {
          cb();
          io.unobserve(e.target);
          callbacks.delete(e.target);
        }
      }
    },
    { rootMargin: '100% 0px 100% 0px' },
  );
  return io;
}

/** Calls `near()` once, when `el` comes within one screen of the view. Returns the cleanup. */
export function whenNear(el, near) {
  if (!el) return () => {};
  if (NO_VIRTUAL) {
    near();
    return () => {};
  }
  callbacks.set(el, near);
  observer().observe(el);
  return () => {
    callbacks.delete(el);
    io?.unobserve(el);
  };
}
