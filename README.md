# Six Passengers

An interactive horror film for 3 to 8 friends. One big screen, everyone votes from their phone.

Open the site on a laptop or TV, scan the QR code with your phones, press Start.

- `story.js` the whole script, choices and clues (spoilers)
- `art.js`, `stage.js` the drawings and the camera
- `sound.js`, `voices.json` effects and voices (voices made with Kokoro, Apache 2.0)
- `net.js`, `phone.js`, `app.js` phones, voting and the game

Runs as a static site with no server of its own. Phones connect through public MQTT brokers (HiveMQ, EMQX).
