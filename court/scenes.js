/* Guilty, Obviously: every picture. The sets are in court/p, the people are in toys */
const CP = n => plate('court', n), CLK = (x, y, s, e) => at(x, y, s, toy('clerk', e), 'cl');
const CS = {
  court: (m = 'calm', D, e = 'neutral') => F16(`${CP('wide_' + (m === 'mad' ? 'mad' : 'calm'))}${D ? `<clipPath id="dk"><path d="M0,0H1600V652H0Z"/></clipPath><g clip-path="url(#dk)">${at(396, 486, 1.16, crew(D, e), D.id)}</g>` : ''}${CLK(1430, 640, 1.55)}`),
  judge: m => F16(`<g class="ch" data-n="cat"><g class="m0">${CP('judge_' + m)}</g><g class="m1">${CP('judge_talk')}</g></g>`),
  clerk: (e = 'neutral') => F16(`${CP('desk_b')}${CLK(800, 340, 2.45, e)}${CP('desk_f')}`),
  dock: (p, e = 'neutral') => F16(`${CP('dock_b')}${at(800, 335, 2.45, crew(p, e), p.id)}${CP('dock_f')}`),
  stand: (p, e = 'neutral') => F16(`${CP('stand_b')}<g transform="translate(-380,0)">${at(800, 345, 2.35, crew(p, e), p.id)}<image href="${ROOT}court/p/stand_f.webp" width="1600" height="900"/></g>`),
  exhibit: k => F16(CP('ex_' + k)),
  jail: (p, e = 'sad') => F16(`${CP('jail_b')}${at(622, 410, 2.1, crew(p, e), p.id)}${CP('jail_f')}`),
  free: (p, e = 'cheer') => F16(`${CP('free')}${at(800, 470, 2.2, crew(p, e), p.id)}`),
  all: (ps, e = 'neutral') => F16(`${CP('jury_b')}<clipPath id="jc"><path d="M0,0H1600V720H0Z"/></clipPath><g clip-path="url(#jc)">${row(ps, 470, ps.length > 6 ? 1.25 : ps.length > 4 ? 1.45 : 1.7, e, 70, 1530)}</g>${CP('jury_f')}`),
};
