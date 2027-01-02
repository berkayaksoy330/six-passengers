# Nightliar

Party games for liars. One big screen, a phone each, nothing to install. Play it at https://berkayaksoy330.github.io/six-passengers

**On the shelf**

- **Guilty, Obviously.** Put a friend on trial for something stupid. They answer one real question: truth, or lie. The nose decides.
- **Worst Heist Ever.** One of you owes $40,000 to a woman with a laundromat, so you all rob a bank. One of you drives by turning a phone.
- **Not a Sound.** Something in the house hunts by sound. It has also learned jokes. Do not laugh.

Lie, and your nose grows. In every game.

**Coming next:** The House Knows, Eleven Fifty-Nine, Do Not Touch Anything, Six Passengers.

## How it is made

A static site, no build step. The big screen runs the game (`core/engine.js`), phones open `play/` and talk to it through a public MQTT relay, encrypted with the room code. Every game is a folder with `film.js` (rules), `scenes.js` (pictures), `lines.json` (words), `voices.json` (speech) and `p/` (3D sets). Players are 3D figures in `toys/`.

Made with free tools: Blender (sets and characters), FluidR3 GM (sampled instruments, MIT), Chatterbox (voices, MIT), MQTT.js (MIT), qrcode-generator (MIT), Barlow (OFL).
