# SAWPD React islands (Bencho)

Interactive [Bencho](https://bencho.dev) blocks mounted into the plain HTML pages.

## Build

Needs Node 20+. From this folder:

```bash
npm install
npm run build
```

Output lands in `dist/` and is served at `/islands/*` by `studio.server`.

## Entries

| Bundle | Page | Mounts |
|--------|------|--------|
| `landing.js` | `landing.html` | Card swap, rolling counter, toast stack, seek, checklist |
| `auth.js` | `auth.html` | Label inputs (email / password / name) |
| `app.js` | `index.html` | Toast stack, seek, aspect, slide-to-confirm |

After changing a block or mount, rebuild and reload the page. The signed-in app’s clip/live/VOD JavaScript is unchanged.
