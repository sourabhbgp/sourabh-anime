#!/usr/bin/env node
// npm --prefix studio run check
// 1. No em-dash anywhere in Studio's own files (code, page, docs).
// 2. No emoji and no exclamation mark in any text the page shows: string literals and JSX text in web/src.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseSync } from 'vite';

const STUDIO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['node_modules', 'dist', '.cache', '.state', 'fixtures']);
const problems = [];

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (SKIP.has(e.name) || e.name.startsWith('.')) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else if (/\.(m?js|jsx|css|html|md|json)$/.test(e.name) && e.name !== 'package-lock.json') out.push(p);
  }
  return out;
}

const DASH = String.fromCharCode(0x2014);
const lineOf = (text, i) => text.slice(0, i).split('\n').length;

// Em-dash anywhere.
for (const f of walk(STUDIO)) {
  const t = fs.readFileSync(f, 'utf8');
  let i = t.indexOf(DASH);
  while (i >= 0) {
    problems.push(`${path.relative(STUDIO, f)}:${lineOf(t, i)}: em-dash`);
    i = t.indexOf(DASH, i + 1);
  }
}

/** The text a user can see: string literals, template text and JSX text (parsed with Vite's oxc parser). */
function visibleText(file, src) {
  const { program, errors } = parseSync(file, src, { lang: file.endsWith('.jsx') ? 'jsx' : 'js' });
  if (errors.length) problems.push(`${path.relative(STUDIO, file)}: could not parse (${errors[0].message})`);
  const out = [];
  const walkNode = (n) => {
    if (!n || typeof n !== 'object') return;
    if (Array.isArray(n)) return n.forEach(walkNode);
    if (n.type === 'Literal' && typeof n.value === 'string') out.push({ at: n.start, text: n.value });
    else if (n.type === 'TemplateElement') out.push({ at: n.start, text: n.value?.cooked ?? '' });
    else if (n.type === 'JSXText') out.push({ at: n.start, text: n.value });
    for (const k in n) if (k !== 'start' && k !== 'end') walkNode(n[k]);
  };
  walkNode(program);
  return out;
}

const EMOJI = /\p{Extended_Pictographic}/u;
for (const f of walk(path.join(STUDIO, 'web'))) {
  if (!/\.jsx?$/.test(f)) continue;
  const src = fs.readFileSync(f, 'utf8');
  for (const { at, text } of visibleText(f, src)) {
    // A Tailwind important class ("!p-0", "text-destructive!") is not copy.
    const words = text
      .split(/\s+/)
      .filter((tok) => !(/^!?[\w:[\]=*&>.()/%-]+!?$/.test(tok) && /[-:]/.test(tok)))
      .join(' ');
    if (/!/.test(words)) problems.push(`${path.relative(STUDIO, f)}:${lineOf(src, at)}: exclamation mark in "${text.trim().slice(0, 60)}"`);
    if (EMOJI.test(text)) problems.push(`${path.relative(STUDIO, f)}:${lineOf(src, at)}: emoji in "${text.trim().slice(0, 60)}"`);
  }
}

if (problems.length) {
  console.error(problems.join('\n'));
  console.error(`\ncheck: ${problems.length} problem(s)`);
  process.exit(1);
}
console.log('check: no em-dashes, emojis or exclamation marks in Studio text');
