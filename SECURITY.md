# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in AQDI Scientia, please report it responsibly by contacting the maintainers privately rather than opening a public issue.

## Secret & Data Protection Rules

AQDI Scientia enforces strict repository hygiene:
1. Never commit `.env`, `.env.local`, `.env.production`, API keys, tokens, SSH/TLS private keys, or cloud credentials.
2. Never commit private research datasets, unpublished experimental data, or downloaded AI model weights.
3. Run `scientia security audit` before every commit or release.
4. Treat external skill definitions, downloaded papers, and external datasets as untrusted input.
5. Never allow autonomous agents to control physical laboratory hardware without explicit human-in-the-loop approval.
