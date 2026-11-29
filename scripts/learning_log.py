"""Appends one 'today I learned' style entry to learning-log/YYYY-MM.md."""
import datetime as dt
import pathlib
import random

TOPICS = [
    ("React", "useMemo only helps when the computation is expensive; for cheap work it adds overhead."),
    ("React", "Keys should be stable IDs, not array indexes, when list items can be reordered."),
    ("React", "useEffect cleanup runs before the next effect and on unmount, which is where subscriptions should end."),
    ("Next.js", "Server Components can fetch data directly without shipping that code to the browser."),
    ("Next.js", "Use `revalidatePath` after a mutation so cached pages pick up fresh data."),
    ("Next.js", "Route handlers in `app/api/*/route.ts` replace the old `pages/api` pattern."),
    ("Node.js", "`AbortController` lets you cancel fetch calls and timers cleanly."),
    ("Node.js", "Streams keep memory flat when processing large files instead of reading them whole."),
    ("Node.js", "`process.on('unhandledRejection')` is a last resort, not error handling."),
    ("TypeScript", "`satisfies` checks a value against a type without widening the inferred type."),
    ("TypeScript", "Discriminated unions plus a `never` check make switch statements exhaustive."),
    ("TypeScript", "`Readonly<T>` and `as const` prevent accidental mutation of config objects."),
    ("Supabase", "Row Level Security policies should be enabled on every table exposed to the client."),
    ("Supabase", "Use `select('*', { count: 'exact', head: true })` to count rows without fetching them."),
    ("Supabase", "Database functions (RPC) keep multi-step writes atomic."),
    ("PostgreSQL", "A partial index can be much smaller when you only query a subset of rows."),
    ("PostgreSQL", "`EXPLAIN ANALYZE` shows the real plan and timings, not just estimates."),
    ("PostgreSQL", "Use `ON CONFLICT DO UPDATE` for idempotent upserts."),
    ("CSS", "`clamp()` gives fluid font sizes without media queries."),
    ("CSS", "Container queries style a component by its own width, not the viewport."),
    ("Git", "`git switch -c` is a clearer way to create and move to a new branch."),
    ("Git", "`git commit --fixup` plus `rebase --autosquash` keeps history tidy."),
    ("DevOps", "Pin GitHub Action versions so upstream changes don't break your pipeline."),
    ("DevOps", "Cache dependencies in CI keyed on the lockfile hash."),
    ("Security", "Never trust client-side validation alone; validate again on the server."),
    ("Security", "Store secrets in environment variables, never in the repo."),
    ("Architecture", "Idempotent webhook handlers survive retries from payment providers."),
    ("Architecture", "Feature flags let you ship code dark and enable it gradually."),
    ("Testing", "Test behavior through public interfaces, not implementation details."),
    ("Testing", "A small number of end-to-end tests catches wiring bugs unit tests miss."),
]

now = dt.datetime.now(dt.timezone.utc)
log_dir = pathlib.Path("learning-log")
log_dir.mkdir(exist_ok=True)
path = log_dir / f"{now:%Y-%m}.md"

if not path.exists():
    path.write_text(f"# Learning log: {now:%B %Y}\n\n", encoding="utf-8")

topic, note = random.choice(TOPICS)
with path.open("a", encoding="utf-8") as f:
    f.write(f"- **{now:%Y-%m-%d %H:%M} UTC** · `{topic}`: {note}\n")

print(f"Added {topic} entry to {path}")
