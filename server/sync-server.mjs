// Optionaler Sync-Server für Lernwerk: speichert den Fortschritt je Profil und Kurs als JSON-Datei.
// Jede Anfrage braucht ein gültiges Access-Token (JWT) des OIDC-Anbieters; das Profil ist der Claim "sub".
//
//   OIDC_ISSUER=https://id.example.org/application/o/lernwerk/ CORS_ORIGIN=https://lernen.example.org node sync-server.mjs
//
// Weitere Variablen: PORT (8787), DATA_DIR (./data), OIDC_AUDIENCE (optional, prüft den Claim "aud").
// Access-Tokens im JWT-Format werden lokal über die Schlüssel des Anbieters geprüft. Opake Tokens
// (Standard bei Authelia) werden über den UserInfo-Endpunkt des Anbieters geprüft; das Ergebnis wird 60 s gemerkt.
import http from 'node:http'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import path from 'node:path'
import { createRemoteJWKSet, jwtVerify } from 'jose'

const { OIDC_ISSUER, OIDC_AUDIENCE, CORS_ORIGIN = '*', PORT = 8787, DATA_DIR = './data' } = process.env
if (!OIDC_ISSUER) { console.error('OIDC_ISSUER fehlt'); process.exit(1) }
const discovery = await (await fetch(new URL('.well-known/openid-configuration', OIDC_ISSUER.replace(/\/?$/, '/')))).json()
const jwks = createRemoteJWKSet(new URL(discovery.jwks_uri))
const safe = (s) => /^[\w.@|:-]{1,128}$/.test(s)          // verhindert Pfadtricks in sub und Kurs-ID
const MAX_BYTES = 2_000_000
const merker = new Map()                                   // Token -> { sub, bis } für UserInfo-Antworten

/** Liefert das Profil (sub) zu einem Access-Token oder null, wenn das Token nicht gültig ist. */
async function profil(token) {
  if (!token) return null
  if (token.split('.').length === 3) {
    try { return (await jwtVerify(token, jwks, { issuer: discovery.issuer, audience: OIDC_AUDIENCE || undefined })).payload.sub } catch { /* kein gültiges JWT: UserInfo versuchen */ }
  }
  if (!discovery.userinfo_endpoint) return null
  const hit = merker.get(token)
  if (hit && hit.bis > Date.now()) return hit.sub
  try {
    const r = await fetch(discovery.userinfo_endpoint, { headers: { Authorization: `Bearer ${token}`, Accept: 'application/json' } })
    if (!r.ok) return null
    const sub = (await r.json()).sub
    if (merker.size > 1000) merker.clear()
    merker.set(token, { sub, bis: Date.now() + 60_000 })
    return sub
  } catch { return null }
}

const server = http.createServer(async (req, res) => {
  const send = (code, body) => {
    res.writeHead(code, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': CORS_ORIGIN, 'Access-Control-Allow-Headers': 'Authorization, Content-Type', 'Access-Control-Allow-Methods': 'GET, PUT, OPTIONS' })
    res.end(body === undefined ? '' : JSON.stringify(body))
  }
  if (req.method === 'OPTIONS') return send(204)
  const m = /^\/progress\/([^/]+)$/.exec(new URL(req.url, 'http://x').pathname)
  if (!m || !safe(m[1])) return send(404, { error: 'unbekannter Pfad' })
  const sub = await profil((req.headers.authorization || '').replace(/^Bearer /, ''))
  if (!sub) return send(401, { error: 'Token ungültig' })
  if (!safe(sub)) return send(403, { error: 'kein verwertbares Profil' })
  const file = path.join(DATA_DIR, sub.replace(/[^\w.-]/g, '_'), `${m[1]}.json`)
  if (req.method === 'GET') {
    try { return send(200, JSON.parse(await readFile(file, 'utf8'))) } catch { return send(404, { error: 'kein Stand gespeichert' }) }
  }
  if (req.method === 'PUT') {
    let raw = ''
    for await (const chunk of req) { raw += chunk; if (raw.length > MAX_BYTES) return send(413, { error: 'zu groß' }) }
    let data
    try { data = JSON.parse(raw) } catch { return send(400, { error: 'kein JSON' }) }
    if (data?.v !== 1 || typeof data.cards !== 'object') return send(400, { error: 'unbekanntes Format' })
    await mkdir(path.dirname(file), { recursive: true })
    await writeFile(file, JSON.stringify(data))
    return send(200, { ok: true })
  }
  send(405, { error: 'Methode nicht erlaubt' })
})
server.listen(PORT, () => console.log(`Lernwerk-Sync auf Port ${PORT}, Anbieter ${discovery.issuer}`))
