# Security

## Supported versions

Only the latest release and `main` get fixes.

## Reporting a problem

Please do not describe a vulnerability in a public issue or pull request. Open an issue titled
"Security contact" without any details; the maintainer answers there with a private way to send
the report. Include what is affected (app, server, sign-in mode), how to reproduce it and what an
attacker gains.

You can expect a first answer within a week. Fixes go into a release, and the report is credited
in the changelog if you wish.

## Scope

In scope: the app (`app/`), the app server (`server/`: sign-in modes, progress storage, static
files, its Content-Security-Policy), the build scripts and the container image. A deployment's own
reverse proxy, identity provider and host are outside this repository; the README describes what
the app expects from them (for header mode: the proxy's addresses in `TRUSTED_PROXY` and its shared
secret in `AUTH_PROXY_SECRET`).
