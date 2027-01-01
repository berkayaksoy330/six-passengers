/* Six Passengers: the whole film as one generator.
   say(WHO, text, view)  a spoken line      act(ms, view)  something we only see or hear
   choice / clues / guess stop the film and ask the players. `view` keys are explained in stage.js. */
const say = (who, t, v = {}) => ({ k: 'say', who, t, v });
const act = (ms, v = {}) => ({ k: 'act', ms, v });
const choice = (id, q, opts, star) => ({ k: 'choice', id, q, opts, star });

/* The creature is different each game: Ines, Cole or June (S.X). Hale is always human. */
const CREATURES = ['INES', 'COLE', 'JUNE'];
const BOARD = { INES: 'It was already on the train when you got on.', COLE: 'It got on the train at the same time as you.', JUNE: 'It was the last one to get on the train.' };
const RED = {
  INES: [['Cole knew Theo before tonight.', 'June is lying about her ticket.', 'Hale has taken this train 41 times.'], ["Cole's last words to Theo were angry ones.", "Hale's wife did not die. She disappeared on this train.", 'June was never going home tonight.']],
  COLE: [['June is lying about her ticket.', 'Ines is not working tonight.', 'Hale has taken this train 41 times.'], ['June was never going home tonight.', "Hale's wife did not die. She disappeared on this train.", 'Ines has been on this train before.']],
  JUNE: [['Cole knew Theo before tonight.', 'Ines is not working tonight.', 'Hale has taken this train 41 times.'], ["Cole's last words to Theo were angry ones.", "Hale's wife did not die. She disappeared on this train.", 'Ines has been on this train before.']],
};
const clueList = (X, n) => [...(n === 1 ? ['It has to touch you before it can take you.', BOARD[X]] : ['It does not breathe.', 'Its hands are never warm.']), ...RED[X][n - 1]];
const lie = (X, n) => ({ INES: [BOARD.JUNE, BOARD.COLE], COLE: [BOARD.INES, BOARD.JUNE], JUNE: [BOARD.INES, BOARD.COLE] })[X][n - 1];
const NAMES = { COLE: 'Cole', INES: 'Ines', HALE: 'Hale', JUNE: 'June', THEO: 'Theo', MARA: 'Mara' };

function* story(S) {
  const X = S.X = S.X || 'INES', is = n => X === n;
  /* ---------- 1. The last train ---------- */
  yield act(2600, { X, bg: 'black', amb: 'station', card: '11:52 PM' });
  yield act(7500, { bg: 'car', show: ['HALE', 'INES'], pan: [0, 1560], amb: 'station', card: '', fog: 1, land: 'still' });
  yield act(2600, { show: ['HALE', 'INES', 'MARA', 'THEO', 'COLE'], cam: [1160, 430, 1.35], sfx: 'steps' });
  yield say('THEO', 'Why is it colder in here than outside?', { e: 'smile' });
  yield say('COLE', 'Sit down and be quiet.', { e: 'angry' });
  yield say('THEO', "He's fun, right? I'm Theo. That's just some guy.", { e: 'smile' });
  yield say('MARA', 'Mara.', { e: 'smile' });
  yield act(3200, { bg: 'smiley', sfx: 'squeak' });
  yield say('THEO', 'Mara, meet the only happy person on this train.', { bg: 'car', e: 'smile' });
  yield say('HALE', "You shouldn't have taken the last train.", { e: 'neutral' });
  yield say('THEO', 'Great. Thanks, Grandpa.', { e: 'smile' });
  yield act(1700, { cam: 'door', sfx: 'doorbeep', ex: { THEO: 'neutral' } });
  yield act(1900, { cam: 'glass', outside: 'JUNE', outEx: 'scared', outFog: is('JUNE') ? 0 : 1, sfx: 'bang', bang: 1 });
  yield say('JUNE', 'Wait! Please! Open the door!', { cam: 'glass', out: 1, sfx: 'bang', bang: 1 });
  yield say('HALE', 'The doors are closed. Leave them closed.', { bang: 0 });
  yield say('INES', "She's freezing. Somebody let her in.", { e: 'sad' });
  yield act(1500, { cam: 'glass', sfx: 'bang', bang: 1 });
  S.open = yield choice('open', 'A girl is locked outside. Open the door?',
    [['yes', 'Open it'], ['no', 'Keep it shut']], 'no');
  if (S.open === 'yes') {
    yield act(2200, { sfx: 'dooropen', outside: '', doorOpen: 1, bang: 0, cam: 'door', outFog: 0 });
    yield act(2600, { bg: 'grab', sfx: 'grab' });
    yield act(1700, { bg: 'car', show: ['HALE', 'INES', 'MARA', 'THEO', 'COLE', 'JUNE'], doorOpen: 0, land: 'night', amb: 'train', cam: 'JUNE', ex: { JUNE: 'scared' }, sfx: 'doorshut' });
    yield say('JUNE', 'Thank you. I owe you one.', { e: 'smile' });
  } else {
    yield act(3200, { land: 'night', amb: 'train', sfx: 'bang', bang: 1, outDrift: 1, cam: 'door' });
    yield act(2600, { outside: '', bang: 0, outFog: 0, outDrift: 0, cam: 'MARA', ex: { MARA: 'sad' } });
    yield act(2000, { show: ['HALE', 'INES', 'MARA', 'THEO', 'COLE', 'JUNE'], cam: 'JUNE', sfx: 'slam', ex: { JUNE: 'angry' } });
    yield say('THEO', 'Hey! You made it!', { e: 'smile' });
    yield say('JUNE', 'Thanks for nothing.', { e: 'angry' });
    if (is('JUNE')) { yield act(2200, { at: { JUNE: [900, 15] }, cam: [840, 420, 1.9], ex: { JUNE: 'neutral', THEO: 'neutral' }, sfx: 'cloth' }); yield act(300, { at: { JUNE: null }, cam: 'wide' }); }
  }

  /* ---------- 2. The bandage ---------- */
  yield say('COLE', "Where's your ticket?", { e: 'angry' });
  yield say('JUNE', "On my phone. My phone's dead.", { e: 'scared' });
  yield say('THEO', 'Six strangers on a night train. This is exactly how people die in movies.', { e: 'smile' });
  yield act(1800, { at: { COLE: [985, 20] }, cam: [870, 420, 1.9], ex: { COLE: 'angry', THEO: 'scared' }, sfx: 'grab' });
  yield say('COLE', 'I said sit down.', { e: 'angry', cam: [870, 420, 1.9] });
  yield say('THEO', 'Ow!', { e: 'scared', cam: [870, 420, 1.9], sfx: 'thud' });
  yield act(1900, { at: { COLE: null, INES: [935, 15] }, cam: [850, 420, 1.9], ex: { INES: 'neutral', THEO: 'sad', COLE: 'neutral' } });
  yield say('INES', 'Give me your hand.', { e: 'smile', cam: [850, 420, 1.9] });
  yield act(4200, { bg: 'wrap', sfx: 'cloth' });
  yield say('THEO', 'Are you a nurse?', { bg: 'car', e: 'neutral', cam: [850, 420, 1.9] });
  yield say('INES', 'Since before you were born.', { e: 'smile', cam: [850, 420, 1.9] });
  yield say('THEO', "You don't look it.", { e: 'smile', cam: [850, 420, 1.9] });
  yield say('INES', "You're sweet.", { e: 'smile', cam: [850, 420, 1.9] });
  yield act(3000, { at: { INES: null }, cam: 'THEO', phones: 1, sfx: 'music', ex: { THEO: 'closed' } });
  yield act(1400, { amb: 'tunnel', sfx: 'whoosh', land: 'tunnel', flick: 1 });
  yield act(2600, { dark: 1, sfx: 'breath' });
  yield say('THEO', "Very funny. Who's touching my...", { dark: 1, blind: 1 });
  yield act(2200, { sfx: 'stopmusic' });
  yield act(3600, { dark: 0, flick: 0, amb: 'train', land: 'night', bg: 'seat', show: ['HALE', 'INES', 'MARA', 'COLE', 'JUNE'], sfx: 'sting' });
  yield say('JUNE', 'Where is he?', { bg: 'car', e: 'scared' });
  yield say('COLE', 'Theo? THEO!', { e: 'scared' });
  yield say('HALE', 'It always starts with one.', { e: 'sad' });
  yield say('SPEAKER', 'Five passengers remain.', { cam: 'wide', sfx: 'chime' });
  yield { k: 'clues', n: 1, who: ['COLE', 'INES', 'JUNE', 'HALE'] };

  /* ---------- 3. One bag ---------- */
  yield say('MARA', 'Nobody just walks off a moving train.', { e: 'scared' });
  yield say('HALE', 'Nobody walked.', { e: 'neutral' });
  yield say('INES', "Let's stay calm. We can check our bags. Start with mine.", { e: 'smile' });
  yield act(3600, { bg: 'case', sfx: 'zip' });
  yield act(3200, { bg: 'car', cam: 'COLE', sfx: 'tinny', ex: { COLE: 'scared' }, bag: ['COLE'] });
  yield act(1800, { cam: 'HALE', bag: ['COLE', 'HALE'], ex: { HALE: 'scared' }, sfx: 'drag' });
  yield say('JUNE', 'Why are you both hiding your bags?', { e: 'angry' });
  yield say('SPEAKER', 'Tunnel in one minute.', { cam: 'wide', sfx: 'chime' });
  yield say('MARA', 'We only have time for one.', { e: 'neutral' });
  S.bag = yield choice('bag', 'Whose bag do you open?', [['COLE', "Cole's bag"], ['HALE', "Hale's bag"]], 'COLE');
  if (S.bag === 'COLE') {
    yield act(4200, { bg: 'bagCole', sfx: 'zip' });
    yield say('COLE', "He's my brother. He ran away from home and I came to get him.", { bg: 'car', e: 'sad' });
    yield say('JUNE', "Then why didn't you say so?", { e: 'angry' });
    yield say('COLE', 'Because I reached for him in the dark, and this is all I got. And I knew how it would look.', { e: 'sad', sfx: 'stopmusic' });
  } else {
    yield act(5200, { bg: 'bagHale', sfx: 'zip' });
    yield say('HALE', 'Rose. My wife. I went to get coffee. I was gone for two minutes.', { bg: 'car', e: 'sad' });
    yield say('MARA', 'When was this?', { e: 'sad' });
    yield say('HALE', 'Forty-one years ago tonight.', { e: 'sad', sfx: 'stopmusic' });
  }
  yield act(1500, { bag: [], at: { COLE: [500, 10] }, cam: [400, 420, 1.9], ex: { COLE: 'angry', HALE: 'scared' }, sfx: 'thud' });
  yield say('COLE', 'You knew! You sat there and you KNEW!', { e: 'angry', cam: [400, 420, 1.9] });
  yield act(1300, { at: { JUNE: [610, 25] }, cam: [500, 420, 1.7], ex: { JUNE: 'angry' }, sfx: 'grab' });
  yield say('JUNE', 'Stop it!', { e: 'angry', cam: [500, 420, 1.7] });
  yield act(2600, { at: { COLE: null, JUNE: null, INES: [430, 15] }, cam: [370, 420, 1.9], ex: { INES: 'sad', HALE: 'sad', COLE: 'neutral' }, sfx: 'cloth' });
  yield act(2800, { at: { INES: [2090, 15] }, blanket: 1, cam: [2030, 420, 1.9], ex: { INES: 'smile', JUNE: 'sad' }, sfx: 'cloth' });
  yield say('INES', 'There. Nobody else is getting hurt tonight.', { e: 'smile', cam: [2030, 420, 1.9] });
  yield act(1200, { at: { INES: null }, cam: 'wide', flick: 1, sfx: 'whoosh' });

  /* ---------- 4. The split ---------- */
  yield say('HALE', "There's a cabin at the front, with a passenger list. It will tell us who doesn't belong here.", { e: 'neutral', flick: 0 });
  yield say('COLE', 'Nobody leaves this carriage.', { e: 'angry' });
  yield say('HALE', "Then I'll go alone. Mara? Are you coming?", { e: 'neutral' });
  S.go = yield choice('go', 'Hale wants to go to the front. Go with him?',
    [['yes', 'Go with Hale'], ['no', 'Lock the door and stay']], 'no');
  const scare = { bg: 'slam', sfx: 'scare' };
  let R;                                   // the three people left beside Mara
  if (S.go === 'yes') {
    const V = is('JUNE') ? 'INES' : 'JUNE', O = is('JUNE') ? 'JUNE' : 'INES'; S.gone = V; S.third = 'HALE'; R = ['COLE', O, 'HALE'];
    yield act(3000, { bg: 'corridor', sfx: 'steps', amb: 'tunnel' });
    yield act(1100, scare);
    yield act(1900, { bg: 'corridor', sfx: 'heart' });
    yield act(3600, { bg: 'cabin', show: ['MARA', 'HALE'], at: { MARA: [420, 60], HALE: [1180, 50] }, cam: [800, 450, 1], ex: { MARA: 'scared', HALE: 'neutral' }, sfx: 'metal' });
    yield act(3600, { bg: 'note' });
    yield say('MARA', "June didn't have a ticket. That's five.", { bg: 'cabin', cam: 'MARA', e: 'neutral' });
    yield say('HALE', "So who's the sixth?", { cam: 'HALE', e: 'scared' });
    yield act(4200, { bg: 'cctv', cc: 1, V, sfx: 'static' });
    yield act(3800, { cc: 2, sfx: 'sting' });
    yield act(1500, { cc: 3, sfx: 'static' });
    yield act(2600, { cc: 4, sfx: 'boom' });
    yield act(1800, { bg: 'corridor', sfx: 'run' });
    yield act(2200, { bg: 'car', at: { MARA: null, HALE: null, [O]: [1900, 0], COLE: [2560, 0] }, show: ['HALE', 'MARA', 'COLE', O], cam: [2200, 430, 1.25], amb: 'train', ex: { COLE: 'scared', [O]: 'sad' }, blanket: 0 });
    yield say('COLE', "I was trying to get the door open! I didn't see anything!", { e: 'scared' });
    yield say(O, O === 'INES' ? 'I closed my eyes for one second.' : 'I only closed my eyes for a second!', { e: O === 'INES' ? 'sad' : 'scared' });
    yield act(3200, { bg: 'cuffs', O, sfx: 'sting' });
    const wrote = is('JUNE') ? S.open === 'no' : S.open === 'yes';
    yield act(4400, { bg: wrote ? 'message' : 'handprint', word: is('COLE') ? 'INES' : 'COLE', sfx: 'squeak' });
    yield act(200, { bg: 'car', at: { [O]: null, COLE: null }, cam: 'wide' });
  } else {
    const D = is('COLE') ? 'INES' : 'COLE'; S.gone = 'HALE'; S.third = 'JUNE'; R = ['COLE', 'INES', 'JUNE'];
    yield act(2600, { show: ['INES', 'MARA', 'COLE', 'JUNE'], cam: 'wide', sfx: 'slam' });
    const two = [2030, 420, 1.9], cole = [1190, 420, 1.9];
    if (is('COLE')) {
      yield act(2600, { at: { INES: [1260, 15] }, cam: cole, cups: 'JUNE', ex: { INES: 'smile', COLE: 'neutral' }, sfx: 'pour' });
      yield say('INES', 'Drink something, love. It warms you up.', { e: 'smile', cam: cole });
      yield say('COLE', 'I said no.', { e: 'angry', cam: cole });
    } else {
      yield act(2600, { at: { INES: [2090, 15] }, cam: two, cups: is('JUNE') ? 'COLE' : 'JUNE COLE', ex: { INES: 'smile', JUNE: 'neutral' }, sfx: 'pour' });
      if (is('INES')) { yield say('JUNE', "You're not having any?", { e: 'neutral', cam: two }); yield say('INES', "I'm fine, love.", { e: 'smile', cam: two }); }
      else { yield say('INES', "You haven't touched yours, love.", { e: 'sad', cam: two }); yield say('JUNE', "I'm not cold.", { e: 'smile', cam: two }); }
    }
    yield act(1300, { at: { INES: null }, cam: 'wide', sfx: 'static', cups: 0 });
    yield say('HALE', "Mara? There's nobody driving. Six passengers, four tickets.", { radio: 1, cam: 'MARA', ex: { MARA: 'scared' } });
    yield say('HALE', "And there's a picture here, from that night. I know that face. Sitting right next to Rose. Hasn't aged a...", { radio: 1, cam: 'COLE', ex: { COLE: 'scared' } });
    yield act(1100, scare);
    yield act(2400, { bg: 'car', dark: 1, sfx: 'boom' });
    yield act(2600, { dark: 0, at: { [X]: [150, 0], [D]: [520, 0] }, cam: [360, 430, 1.5], ex: { [X]: 'neutral', [D]: 'scared' }, sfx: 'sting' });
    yield act(2800, { bg: 'lock', sfx: 'ice' });
    yield say('MARA', 'Who touched the door?', { bg: 'car', e: 'angry' });
    const deny = { COLE: 'I never touched it.', INES: "It wasn't me, love.", JUNE: "Don't look at me!" };
    for (const n of [D, X]) yield say(n, deny[n], { e: n === 'COLE' ? 'angry' : 'scared' });
    yield say('JUNE', "That didn't even sound like him!", { e: 'scared' });
    yield act(200, { at: { [X]: null, [D]: null }, cam: 'wide', blanket: 0 });
  }
  yield say('SPEAKER', 'Four passengers remain.', { cam: 'wide', sfx: 'chime' });
  yield { k: 'clues', n: 2, who: R };

  /* ---------- 5. The hand ---------- */
  const other = R[1], third = R[2];
  yield say('MARA', 'Next tunnel, we all hold hands. Then we know where everybody is.', { e: 'neutral' });
  yield say('COLE', "I'm not holding anyone's hand.", { e: 'angry' });
  yield other === 'INES' ? say('INES', "I think it's a lovely idea.", { e: 'smile' }) : say('HALE', 'Do as she says.', { e: 'neutral' });
  yield act(2600, { at: { COLE: [1320, 0], [other]: [1800, 0], [third]: [1080, 10] }, cam: [1450, 430, 1.15], ex: { MARA: 'scared', [third]: 'scared' }, sfx: 'heart' });
  yield act(1500, { amb: 'tunnel', land: 'tunnel', flick: 1, sfx: 'whoosh' });
  yield act(2600, { dark: 1, sfx: 'jolt' });
  yield act(3000, { bg: 'darkhand', dark: 0, flick: 0, sfx: 'heart' });
  S.hold = yield choice('hold', 'Someone is holding your hand in the dark.', [['yes', 'Hold on'], ['no', 'Let go']], 'no');
  if (S.hold === 'yes') {
    yield act(2400, { sfx: 'ice' });
    yield say('WHISPER', 'Shh.', { keep: 1 });
    yield act(4000, { bg: 'palm', sfx: 'sting', amb: 'train', land: 'night' });
    yield say('MARA', 'It was so cold. It was like holding ice.', { bg: 'car', e: 'scared' });
  } else {
    const hurt = is('COLE') ? other : 'COLE';
    yield say('WHISPER', "That's all right.", { keep: 1 });
    yield act(1600, { sfx: 'gasp' });
    yield act(4000, { bg: 'wrist', hurt, sfx: 'sting', amb: 'train', land: 'night' });
    yield say(hurt, 'It was right there! It was right next to me!', { bg: 'car', e: 'scared' });
    yield say('MARA', 'Or you did that to yourself.', { e: 'angry' });
  }
  yield say('MARA', 'Hands. Everyone. Show me your hands.', { e: 'angry' });
  yield act(3800, { bg: 'hands', pair: R.filter(n => n !== X) });
  yield act(2600, { bg: 'hide' });
  yield say(X, { INES: 'Mine are always cold, love. Ask any nurse.', COLE: "No. I don't have to prove anything to you.", JUNE: "They're freezing, okay? I was outside." }[X], { bg: 'car', e: { INES: 'smile', COLE: 'angry', JUNE: 'scared' }[X] });

  /* ---------- 6. One must leave ---------- */
  yield say('SPEAKER', 'Final stop approaching. One passenger must leave the train.', { at: { COLE: null, [other]: null, [third]: null }, cam: 'wide', sfx: 'chime' });
  yield act(3200, { cam: 'door', doorOpen: 1, sfx: 'dooropen', amb: 'wind' });
  for (const n of R) {
    if (n === 'COLE') yield say('COLE', "Go on. It's always the angry one, right? My brother is gone, and I'm the one you're all looking at.", { e: 'sad' });
    if (n === 'INES') yield say('INES', "I won't beg. If it makes you feel safe, I'll go. I only ever tried to help.", { e: 'sad' });
    if (n === 'HALE') yield say('HALE', "I'm old, and I've been looking for Rose long enough. If you need a name, use mine.", { e: 'sad' });
    if (n === 'JUNE') yield is('JUNE') ? say('JUNE', 'I never hurt anyone. I just want to get home.', { e: 'sad' })
      : S.open === 'no' ? say('JUNE', 'You already left me outside once. Go ahead. Do it again.', { e: 'angry' })
      : say('JUNE', `You opened a door for me, so listen. I'm shaking. ${is('COLE') ? "Ines is shaking. He isn't." : "Cole's shaking. She isn't."}`, { e: 'scared' });
  }
  S.out = yield choice('out', 'Who do you throw off the train?', R.map(n => [n, NAMES[n]]), R.find(n => n !== X));
  const left = R.filter(n => n !== S.out), human = S.out !== X;
  yield act(1900, { at: { [S.out]: [2740, 20] }, cam: [2790, 420, 1.5], ex: { [S.out]: human ? 'scared' : 'smile' }, sfx: 'grab' });
  yield say(S.out, human ? { COLE: 'Mara. Watch the glass. Just watch the...', INES: 'Feel their hands, Mara. Please. Feel their...', HALE: 'If you see Rose, tell her I came back.', JUNE: 'I never even told you what I was running from.' }[S.out]
    : { INES: 'Oh, sweetheart.', COLE: 'See you at the last stop.', JUNE: "That's okay. I know the way." }[S.out], { e: human ? (S.out === 'COLE' || S.out === 'INES' ? 'scared' : 'sad') : 'smile', cam: [2790, 420, 1.7] });
  yield act(2600, { show: ['MARA', ...left], at: { [S.out]: null }, cam: 'door', sfx: 'fall' });
  yield act(2200, { doorOpen: 0, amb: 'train', sfx: 'doorshut' });
  yield say('SPEAKER', 'Three passengers remain.', { cam: 'wide', sfx: 'chime' });

  /* ---------- 7. The last stop ---------- */
  yield act(5200, { land: 'dawn', amb: 'stop', cam: [2200, 430, 1.1], button: 1, ex: { MARA: 'neutral', [left[0]]: 'neutral', [left[1]]: 'neutral' }, sfx: 'brake' });
  yield act(2600, { cam: 'glass', outside: S.out, outEx: 'scared', outFog: human ? 1 : 0, sfx: 'scare', bang: 1 });
  yield say(S.out, "You got it wrong! It's still in there with you! Open the door!", { cam: 'glass', out: 1, sfx: 'bang', bang: 1 });
  yield act(3800, { cam: 'glassclose', sfx: 'bang' });
  const beside = human ? X : left[0], near = { [beside]: [1690, 0] };   // same words whether they are human or not
  yield say(beside, { INES: "Don't look, love. It's only a trick.", COLE: "Don't. Don't you dare.", JUNE: "Please don't open it. Please." }[beside], { e: beside === 'INES' ? 'smile' : 'scared', at: near, cam: [1630, 420, 1.9], bang: 0, ex: { MARA: 'scared' } });
  yield act(2200, { cam: 'glass', sfx: 'bang', bang: 1, at: { [beside]: null } });
  S.last = yield choice('last', 'Open the door?', [['yes', 'Open it'], ['no', 'Keep it shut']], 'yes');
  yield { k: 'guess' };
  S.end = !human && S.last === 'no' ? 'A' : human && S.last === 'yes' ? 'B' : 'C';

  /* ---------- endings ---------- */
  if (S.end === 'A') {
    yield act(3000, { cam: 'glassclose', bang: 0, outEx: 'neutral', amb: 'none' });
    yield act(4200, { outEx: 'blank', frost: 1, sfx: 'ice' });
    yield act(4200, { sun: 1, outside: '', frost: 0, amb: 'dawn' });
    yield say('SPEAKER', 'Last stop. Mind the step.', { cam: 'door', sfx: 'chime' });
    const mid = is('COLE') ? 'INES' : 'COLE', side = is('JUNE') ? 'INES' : 'JUNE';
    yield act(6000, { phones: 0, bg: 'platform', show: ['THEO', mid, 'ROSE', 'HALE', side], at: { THEO: [520, 60], [mid]: [760, 30], ROSE: [1130, 60], HALE: [1370, 40], [side]: [180, 70] }, cam: [800, 450, 1], ex: { THEO: 'closed', [mid]: 'sad', ROSE: 'closed', HALE: 'sad', [side]: 'smile' } });
    yield say('THEO', 'Did I miss my stop?', { e: 'smile', cam: [630, 430, 1.7] });
    if (is('COLE')) {
      yield say('INES', 'Your brother was looking for you.', { e: 'sad', cam: [700, 430, 1.8] });
      yield say('THEO', "I don't have a brother.", { e: 'neutral', cam: [560, 430, 2.1] });
      yield act(2200, { sfx: 'boom' });
    } else yield act(2800, { ex: { COLE: 'cry' }, cam: [700, 430, 1.9] });
    yield say('ROSE', "You took your time. Where's my coffee?", { e: 'smile', cam: [1250, 430, 1.8], ex: { HALE: 'cry' } });
    yield act(4500, { cam: [800, 450, 1], white: 1 });
    yield act(3800, { bg: 'black', white: 0, card: 'Daylight' });
  } else if (S.end === 'B') {
    yield act(2400, { outside: '', doorOpen: 1, bang: 0, outFog: 0, cam: 'door', sfx: 'dooropen' });
    yield act(1600, { show: ['MARA', ...left.filter(n => n !== X), S.out], at: { [S.out]: [2560, 10] }, cam: [2560, 420, 1.6], ex: { [S.out]: 'scared' }, sfx: 'thud' });
    yield say(S.out, is('COLE') ? "It's him. It's HIM!" : "It's her. It's HER!", { e: 'scared', cam: [2560, 420, 1.7] });
    yield act(3400, { cam: X, sfx: 'boom' });
    yield act(6500, { bg: 'crowd', show: [X], at: { [X]: [800, 40] }, cam: [800, 450, 1], ex: { [X]: 'neutral' }, amb: 'crowd' });
    yield act(2400, { cam: [960, 450, 1.3], glove: 1 });
    yield say(X, { INES: "Oh, you've cut yourself. Give me your hand.", COLE: 'Careful, man. Long way down. Give me your hand.', JUNE: "Sorry, I'm so cold. Can you give me your hand?" }[X], { e: 'smile', cam: [860, 400, 1.9] });
    yield act(4200, { bg: 'black', amb: 'none', sfx: 'boom', card: 'It Got Off With You' });
  } else {
    if (human) {
      yield act(3800, { bang: 0, outEx: 'sad', cam: 'glass', amb: 'none' });
      yield act(2600, { outside: '', outFog: 0.3 });
      yield say(X, { INES: "You did the right thing. You're shaking. Give me your hand.", COLE: 'You did the right thing. Come on. Give me your hand.', JUNE: "I knew you'd keep me safe. Give me your hand." }[X], { e: 'smile', at: { [X]: [1690, 0] }, cam: [1630, 420, 1.9], ex: { MARA: 'sad' } });
    } else {
      yield act(2400, { outside: '', doorOpen: 1, bang: 0, cam: 'door', sfx: 'dooropen' });
      yield act(2200, { show: ['MARA', ...left, X], at: { [X]: [2740, 0] }, cam: [2740, 420, 1.5], ex: { [X]: 'neutral' }, amb: 'none' });
      yield say(X, { INES: "It's all right. I'm not angry. Give me your hand.", COLE: "Told you I'd see you here. Give me your hand.", JUNE: 'You opened the door for me. Now give me your hand.' }[X], { e: 'smile', cam: [2740, 420, 1.9] });
    }
    yield act(3600, { dark: 1, sfx: 'ice' });
    yield act(2600, { dark: 0, bg: 'black', card: '11:52 PM', amb: 'station' });
    yield act(6200, { bg: 'car', card: '', show: [X], at: { [X]: null }, doorOpen: 0, land: 'still', outside: '', outFog: 0, button: 0, pan: [300, 1560], smile: 1, sfx: 'laugh' });
    yield act(3400, { cam: X, ex: { [X]: 'neutral' } });
    yield act(2600, { cam: 'eyes', ex: { [X]: 'camera' }, sfx: 'boom' });
    yield act(4600, { bg: 'black', amb: 'none', smile: 0, card: 'Six passengers.\nOne of them is not human.' });
  }
  yield { k: 'end' };
}
if (typeof module !== 'undefined') module.exports = { story, CREATURES, clueList, lie, NAMES };
