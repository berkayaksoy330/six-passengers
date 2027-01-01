/* Phones and the big screen talk through free public MQTT brokers over secure websockets.
   Several brokers are used at once, so any of them can fail. Messages are encrypted with a key made from the room code. */
const BROKERS = ['wss://broker.hivemq.com:8884/mqtt', 'wss://broker.emqx.io:8084/mqtt', 'wss://test.mosquitto.org:8081/mqtt'];
class Link {
  constructor(code, { onMsg, onState }) { this.code = code; this.onMsg = onMsg; this.onState = onState || (() => {}); this.cl = []; this.seen = new Set(); this.subs = []; }
  async open(topics) {
    const te = new TextEncoder(), own = new URLSearchParams(location.search).get('b'), list = own && /^ws:\/\/(localhost|127\.0\.0\.1):\d+$/.test(own) ? [own] : BROKERS;
    if (crypto.subtle) { const h = new Uint8Array(await crypto.subtle.digest('SHA-256', te.encode('sixpassengers|' + this.code))); this.base = 'sixpassengers/' + [...h.slice(0, 9)].map(b => b.toString(16).padStart(2, '0')).join(''); this.key = await crypto.subtle.importKey('raw', h.slice(16), 'AES-GCM', false, ['encrypt', 'decrypt']); }
    else this.base = 'sixpassengers/p-' + this.code;
    this.subs = topics.map(t => `${this.base}/${t}`);
    this.cl = list.map(u => { const c = mqtt.connect(u, { clientId: 'sp_' + Math.random().toString(36).slice(2, 14), clean: true, reconnectPeriod: 2500, connectTimeout: 9000, keepalive: 25 });
      c.on('connect', () => { c.subscribe(this.subs, { qos: 1 }); this.state(); }); c.on('close', () => this.state()); c.on('error', () => {}); c.on('message', (t, p) => this.recv(t, p)); return c; });
  }
  get up() { return this.cl.some(c => c.connected); }
  state() { if (this.up !== this.was) { this.was = this.up; this.onState(this.up); } }
  async recv(t, p) { if (!p.length) return; try { const m = await this.dec(p); if (this.seen.has(m._i)) return; this.seen.add(m._i); if (this.seen.size > 3000) this.seen.clear(); this.onMsg(t.slice(this.base.length + 1), m); } catch {} }
  async dec(p) { if (!this.key) return JSON.parse(new TextDecoder().decode(p)); return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: p.slice(0, 12) }, this.key, p.slice(12)))); }
  async send(topic, m, retain = false) {
    let d = new TextEncoder().encode(JSON.stringify({ ...m, _i: Math.random().toString(36).slice(2) + Date.now().toString(36) }));
    if (this.key) { const iv = crypto.getRandomValues(new Uint8Array(12)), e = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, this.key, d)); d = new Uint8Array(12 + e.length); d.set(iv); d.set(e, 12); }
    for (const c of this.cl) if (c.connected) c.publish(`${this.base}/${topic}`, mqtt.Buffer ? mqtt.Buffer.from(d) : d, { qos: 1, retain });
  }
  clear(topics) { for (const c of this.cl) if (c.connected) for (const t of topics) c.publish(`${this.base}/${t}`, '', { qos: 0, retain: true }); }
  close() { this.cl.forEach(c => c.end(true)); this.cl = []; }
}
