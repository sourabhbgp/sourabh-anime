// Where things live. Studio code is in studio/, the boards are anywhere under the repo.
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const STUDIO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const REPO = path.resolve(STUDIO, '..');
// Local state (which boards are added, per-board switches). Not in git. Tests point it elsewhere.
export const STATE_DIR = process.env.STUDIO_STATE ? path.resolve(process.env.STUDIO_STATE) : path.join(STUDIO, '.state');
// Thumbnails. Outside projects/ so they never go to HF.
export const CACHE_DIR = process.env.STUDIO_CACHE ? path.resolve(process.env.STUDIO_CACHE) : path.join(STUDIO, '.cache');
export const DIST_DIR = path.join(STUDIO, 'dist');
export const PORT = Number(process.env.STUDIO_PORT || 4747);
export const HOST = '127.0.0.1';

/** A short URL-safe id for a board folder: projects/<p>/<b> -> <p>--<b>; fixtures get fx-. */
export function boardIdOf(absDir) {
  const rel = path.relative(REPO, absDir).split(path.sep);
  if (rel[0] === 'projects' && rel.length === 3) return `${rel[1]}--${rel[2]}`;
  if (rel[0] === 'studio' && rel[1] === 'fixtures' && rel.length === 4) return `fx-${rel[2]}--${rel[3]}`;
  // Outside the repo (test copies in a temp folder): the last two folder names.
  const parts = absDir.split(path.sep).filter(Boolean).slice(-2);
  return `x-${parts.join('--')}`.replace(/[^A-Za-z0-9._-]+/g, '-');
}

export const FRAME_ID = /^[A-Za-z0-9.-]+$/;
