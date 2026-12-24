# Slowglass

**Web pages in, books out.**

A personal EPUB reader, served from a Mac mini at home. It turns web pages into EPUBs, and you read, highlight and annotate them on a phone or MacBook, online or offline.

The full requirements live in the [product requirements doc](https://claude.ai/artifact/2GoxZYERMP7uikHTNQVj38).

## Why

Most of what I read is Substack posts and developer blogs, and a browser tab is a poor place to read them closely. As EPUBs they get what a normal book has: highlights, notes, bookmarks, offline reading and a saved place on every device.

The top priority is converting web pages well. ElevenReader's conversion is the quality bar.

## The shape of it

```
capture   →   convert   →   store   →   read
(link,        (clean         (Mac mini,   (phone or MacBook,
 extension,    EPUB)          Postgres)    offline first, synced)
 Shortcut)
```

1. **Capture.** Paste a link for a public page. For paid posts, send the page from a logged-in browser: an extension on the MacBook, a Shortcut on the iPhone.
2. **Convert.** Keep the text, headings, lists, quotes, images, captions, footnotes and code. Remove navigation, ads, subscribe boxes and share buttons. AI may choose what to keep, but never rewrites the text.
3. **Store.** Each conversion is a new version, never an overwrite, so highlights don't break.
4. **Read.** Highlights, bookmarks, notes in a side panel, a dictionary and AI help on a selected passage, all working offline and syncing when the connection returns.

## Scope

- **In:** one reader (me), a phone and a MacBook, EPUB uploads, AI explanations (local model first, Claude as fallback), and a short daily list of suggested articles.
- **Out for now:** audio, other users, a native iOS app, and DRM-protected books.

## Proposed stack

- **App:** an installable web app (PWA) in React and TypeScript that works on the device first and uses the network only to sync.
- **Rendering:** [foliate-js](https://github.com/johnfactotum/foliate-js), pinned to one version.
- **Server:** FastAPI (Python) and Postgres, with EPUBs stored as files. Its OpenAPI spec is the contract the app's client is generated from.
- **Hosting:** Docker on an M4 Mac mini (24 GB), reached over Tailscale with HTTPS. CI/CD through GitHub Actions.

## Build order

Conversion comes first: it is the top priority and the main risk, and it can be tested in Apple Books before the reader exists.

1. Substack converter
2. Conversion test set
3. Server and basic reader
4. Offline reading
5. Highlights, bookmarks and side-panel notes
6. Sync
7. Paid-post capture
8. Dictionary and AI
9. Discovery
