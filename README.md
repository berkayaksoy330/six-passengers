# Nightliar

Films and party games for 2 to 8 friends. One big screen, everyone's phone, nothing to install.

Live: https://berkayaksoy330.github.io/six-passengers

- `index.html` the shelf, `play/` the phone page
- `core/` the shared engine: room, votes, timing, music, characters, end pictures
- `core/films.js` the list of films. Each film has its own folder with `film.js` (story), `scenes.js` (pictures), `lines.json` (subtitles) and `voices.json` (speech)
- `train/` Six Passengers, the first film, runs on its own older engine

Voices: Kokoro TTS (Apache 2.0). Fonts: Barlow (OFL). Phones connect through public MQTT brokers, messages are encrypted with a key made from the room code.
