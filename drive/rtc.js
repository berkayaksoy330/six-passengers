/* Direct phone-to-screen connection for steering. The relay only introduces the two; if the direct line fails, steering goes through the relay. */
const ICE = { iceServers: [{ urls: 'stun:stun.l.google.com:19302' }, { urls: 'stun:stun.cloudflare.com:3478' }] };
const gathered = pc => new Promise(r => { if (pc.iceGatheringState === 'complete') return r(); const t = setTimeout(r, 1800); pc.addEventListener('icegatheringstatechange', () => { if (pc.iceGatheringState === 'complete') { clearTimeout(t); r(); } }); });
const Direct = {
  async call(send) { const pc = new RTCPeerConnection(ICE), ch = pc.createDataChannel('steer', { ordered: false, maxRetransmits: 0 }); await pc.setLocalDescription(await pc.createOffer()); await gathered(pc); send(pc.localDescription); return { pc, ch, answer: sdp => pc.signalingState === 'have-local-offer' && pc.setRemoteDescription(sdp).catch(() => {}) }; },
  async answer(offer, onMsg, send) { const pc = new RTCPeerConnection(ICE); pc.ondatachannel = e => { e.channel.onmessage = m => { const d = JSON.parse(m.data); if (d.ping) { try { e.channel.send(JSON.stringify(d)); } catch {} } else onMsg(d); }; }; await pc.setRemoteDescription(offer); await pc.setLocalDescription(await pc.createAnswer()); await gathered(pc); send(pc.localDescription); return pc; },
};
