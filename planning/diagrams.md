# System Architecture & Data Flow — plaiground

## Architecture

```
Browser (visitor)
    |
    | HTTPS (Traefik, Let's Encrypt)
    v
Traefik (container: traefik, network: proxy)
    |
    | HTTP (proxy network)
    v
nginx (container: beam-playground, network: proxy)
    |
    | serves static files from bind mount
    v
<repo-root>/  (host filesystem, git repo)
```

## Components

- **Traefik** (traefik:v3.7): reverse proxy, TLS termination, routing by Host header, security headers, rate limiting. Config in the Traefik dynamic config directory.
- **nginx** (nginx:alpine): static file server. Container `beam-playground`, mounted `<repo-root>` → `/usr/share/nginx/html` (read-only).
- **Git repo**: `<repo-root>/`. Source of truth. Pulled/merged from other machines.

## Data Flow

There is no application data. The site is purely static:
1. Visitor requests URL → Traefik routes by Host → nginx serves file → browser renders.

## External Integrations

- Google Fonts (CDN) for Fraunces + Inter
- marked.js (CDN) for markdown rendering in view.html
- Let's Encrypt (via Traefik) for TLS certificates

## Deployment Flow

```
Edit files in <repo-root>/
  → git commit
  → (on server) git pull
  → nginx serves updated files immediately (no restart needed)
```

## Container Management

- Container name: `beam-playground`
- Network: `proxy`
- Restart policy: `unless-stopped`
- Volume: bind mount, read-only
