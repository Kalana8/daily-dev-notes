"""Writes a small code snippet of the day to snippets/YYYY/MM-DD-HHMM.md."""
import datetime as dt
import pathlib
import random

SNIPPETS = [
    ("Debounce a function", "ts", """export function debounce<T extends (...a: any[]) => void>(fn: T, ms = 300) {
  let t: ReturnType<typeof setTimeout>;
  return (...args: Parameters<T>) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), ms);
  };
}"""),
    ("Sleep helper", "ts", "export const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));"),
    ("Group array by key", "ts", """export const groupBy = <T, K extends PropertyKey>(arr: T[], key: (x: T) => K) =>
  arr.reduce((acc, x) => {
    (acc[key(x)] ||= []).push(x);
    return acc;
  }, {} as Record<K, T[]>);"""),
    ("Retry with backoff", "ts", """export async function retry<T>(fn: () => Promise<T>, tries = 3, delay = 500): Promise<T> {
  try {
    return await fn();
  } catch (e) {
    if (tries <= 1) throw e;
    await new Promise((r) => setTimeout(r, delay));
    return retry(fn, tries - 1, delay * 2);
  }
}"""),
    ("useLocalStorage hook", "tsx", """import { useEffect, useState } from "react";

export function useLocalStorage<T>(key: string, initial: T) {
  const [value, setValue] = useState<T>(() => {
    try {
      const raw = localStorage.getItem(key);
      return raw ? (JSON.parse(raw) as T) : initial;
    } catch {
      return initial;
    }
  });
  useEffect(() => {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch {}
  }, [key, value]);
  return [value, setValue] as const;
}"""),
    ("Format currency", "ts", """export const formatMoney = (n: number, currency = "USD", locale = "en-US") =>
  new Intl.NumberFormat(locale, { style: "currency", currency }).format(n);"""),
    ("Chunk an array", "ts", """export const chunk = <T,>(arr: T[], size: number): T[][] =>
  Array.from({ length: Math.ceil(arr.length / size) }, (_, i) => arr.slice(i * size, i * size + size));"""),
    ("Supabase paginated query", "ts", """const PAGE = 20;
const { data, error } = await supabase
  .from("posts")
  .select("id, title, created_at")
  .order("created_at", { ascending: false })
  .range(page * PAGE, page * PAGE + PAGE - 1);"""),
    ("Next.js route handler", "ts", """// app/api/health/route.ts
export async function GET() {
  return Response.json({ ok: true, time: new Date().toISOString() });
}"""),
    ("Express error middleware", "js", """app.use((err, req, res, next) => {
  console.error(err);
  res.status(err.status || 500).json({ error: err.message || "Internal error" });
});"""),
    ("Postgres upsert", "sql", """INSERT INTO profiles (id, username)
VALUES ($1, $2)
ON CONFLICT (id) DO UPDATE SET username = EXCLUDED.username;"""),
    ("Updated-at trigger", "sql", """CREATE OR REPLACE FUNCTION set_updated_at() RETURNS trigger AS $$
BEGIN
  NEW.updated_at = now();
  RETURN NEW;
END $$ LANGUAGE plpgsql;

CREATE TRIGGER trg_updated_at BEFORE UPDATE ON posts
FOR EACH ROW EXECUTE FUNCTION set_updated_at();"""),
    ("Fluid typography", "css", """h1 {
  font-size: clamp(1.75rem, 1rem + 3vw, 3.5rem);
}"""),
    ("Center anything", "css", """.center {
  display: grid;
  place-items: center;
}"""),
    ("Slugify a string", "ts", """export const slugify = (s: string) =>
  s.toLowerCase().trim().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");"""),
    ("Fetch with timeout", "ts", """export async function fetchWithTimeout(url: string, ms = 8000) {
  const ctrl = new AbortController();
  const id = setTimeout(() => ctrl.abort(), ms);
  try {
    return await fetch(url, { signal: ctrl.signal });
  } finally {
    clearTimeout(id);
  }
}"""),
    ("Git: undo last commit, keep changes", "bash", "git reset --soft HEAD~1"),
    ("Find large files in repo history", "bash", """git rev-list --objects --all \\
  | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' \\
  | awk '/^blob/ {print $3, $4}' | sort -nr | head -10"""),
]

now = dt.datetime.now(dt.timezone.utc)
out_dir = pathlib.Path("snippets") / f"{now:%Y}"
out_dir.mkdir(parents=True, exist_ok=True)
path = out_dir / f"{now:%m-%d-%H%M}.md"

title, lang, code = random.choice(SNIPPETS)
path.write_text(
    f"# {title}\n\n_{now:%Y-%m-%d %H:%M} UTC_\n\n```{lang}\n{code}\n```\n",
    encoding="utf-8",
)
print(f"Wrote {path}")
