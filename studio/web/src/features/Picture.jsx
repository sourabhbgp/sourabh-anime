import { useEffect, useRef, useState } from 'react';
import { DEBUG } from '@/lib/store.js';

/**
 * A picture that never blinks. A new version is fetched and decoded off-screen first; then it is laid on top
 * of the old one, and the old one is removed only after the new one has loaded. The first picture fades in.
 * A picture that fails to load is tried again every 2 s (onFail tells the slot to say so).
 */
export function Picture({ src, frame, v, className = '', onFail }) {
  const [layers, setLayers] = useState([]);
  const [tries, setTries] = useState(0);
  const first = useRef(null); // only the very first picture fades in; a redraw is laid over without a fade

  useEffect(() => {
    if (!src) return undefined;
    let gone = false;
    const im = new Image();
    const url = tries ? `${src}?retry=${tries}` : src;
    im.src = url;
    im.decode().then(
      () => {
        if (gone) return;
        onFail?.(false);
        if (!first.current) first.current = url;
        setLayers((l) => [...l.filter((x) => x !== url).slice(-1), url]);
      },
      () => {
        if (gone) return;
        onFail?.(true);
        setTimeout(() => !gone && setTries((n) => n + 1), 2000);
      },
    );
    return () => {
      gone = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [src, tries]);
  useEffect(() => setTries(0), [src]);

  const top = layers[layers.length - 1];
  return layers.map((s) => (
    <img
      key={s}
      src={s}
      alt=""
      draggable={false}
      data-v={s === top ? v : undefined}
      className={`absolute inset-0 size-full object-contain ${s === first.current ? 'arrive' : ''} ${className}`}
      onLoad={
        s === top
          ? () => {
              setLayers((l) => (l.length > 1 && l[l.length - 1] === s ? [s] : l));
              if (DEBUG) {
                window.__studio.shown.push({ frame, v, t: performance.timeOrigin + performance.now() });
                window.__studio.swaps++;
              }
            }
          : undefined
      }
    />
  ));
}

/** Camera boxes and arrows from konte.json (0 to 100 coordinates). Only while camera marks are on (O). */
export function Overlay({ panel }) {
  if (!panel?.box && !panel?.end && !panel?.arrows?.length) return null;
  const rect = (b, color) => b && <rect x={b[0]} y={b[1]} width={b[2]} height={b[3]} stroke={color} fill="none" strokeDasharray="3 2" vectorEffect="non-scaling-stroke" strokeWidth="1.4" />;
  return (
    <svg viewBox="0 0 100 100" preserveAspectRatio="none" className="pointer-events-none absolute inset-0 size-full">
      <defs>
        <marker id="hd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto">
          <path d="M0 0L10 5L0 10z" fill="#e5484d" />
        </marker>
      </defs>
      {rect(panel.box, '#e5484d')}
      {rect(panel.end, '#2f80ed')}
      {(panel.arrows || []).map((a, i) => (
        <line key={i} x1={a[0]} y1={a[1]} x2={a[2]} y2={a[3]} stroke="#e5484d" strokeWidth="2.5" vectorEffect="non-scaling-stroke" markerEnd="url(#hd)" />
      ))}
    </svg>
  );
}
