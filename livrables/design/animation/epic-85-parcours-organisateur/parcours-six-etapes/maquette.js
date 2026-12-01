const id = (value) => document.getElementById(value);
const modelSelect = id('model');
const phaseSelect = id('phase');
const scenarioSelect = id('scenario');
const roleSelect = id('role');
const dialog = id('dialog');
const params = new URLSearchParams(location.hash.slice(1));
const initialModel = Object.hasOwn(models, params.get('modele')) ? params.get('modele') : 'passeport';
const initialPhase = stages.find((stage) => stage.id === params.get('etape'))?.id ?? 'preparation';
const state = {
  model: initialModel,
  phase: initialPhase,
  scenario: '',
  role: params.get('acces') === 'lecture' ? 'reader' : 'manager',
  area: 'overview',
  section: '',
  reading: null,
  publicationIssue: false,
  resolved: new Set(),
};

const model = () => models[state.model];
const isReader = () => state.role === 'reader';
const isClosed = () => state.phase === 'cloture' && ['figee', 'remises', 'resolue'].includes(state.scenario);
const isPublished = () => state.phase === 'publication' && state.scenario === 'publiee';
const isTerminal = () => state.phase === 'fin' || state.phase === 'archive';
const hasParticipation = () => stepIndex() >= 1;
const hasEvents = () => hasParticipation() && !isTerminal() && !model().freeze;
const figures = () => isPublished() ? { enrolled: 12, qualified: null, volume: 0 } : model();
const reviewOptions = () => Object.entries(scenarioLabels[state.phase] ?? {})
  .filter(([key]) => key !== 'gel' || model().freeze);

function chooseScenario(next) {
  const choices = reviewOptions();
  state.scenario = choices.find(([key]) => key === next)?.[0] ?? choices[0]?.[0] ?? '';
  state.resolved = new Set(state.scenario === 'resolue' ? [0, 1] : []);
  if (state.phase === 'publication') state.publicationIssue = state.scenario === 'bloquee';
}

function stepIndex() {
  if (state.phase === 'publication' && !isPublished()) return 0;
  if (state.phase === 'cloture' && !isClosed()) return 2;
  return stages.findIndex((stage) => stage.id === state.phase);
}

function condition() {
  switch (state.phase) {
    case 'preparation': return ['Brouillon', ''];
    case 'publication':
      if (isPublished()) return ['Publiée', 'ok', 'Débute le 7 juin à 9 h'];
      return state.publicationIssue ? ['Brouillon', 'attention'] : ['Prête à publier', 'ok'];
    case 'deroulement': return ['En cours', 'ok', 'Fin prévue le 21 juin à 18 h'];
    case 'cloture':
      if (state.scenario === 'gel') return ['Gel en cours', 'attention'];
      return isClosed() ? ['Clôturée', 'ok'] : ['Clôture attendue', 'attention'];
    case 'fin': return ['Terminée', 'ok'];
    case 'archive': return ['Archivée', 'archive'];
  }
}

function context() {
  switch (state.phase) {
    case 'preparation':
      return ['Préparation', [
        ['configuration', 'Configuration'],
        ...(model().terrain ? [['terrain', 'Commerces et terrain']] : []),
        ['lots', 'Lots'],
      ]];
    case 'publication':
      return ['Publication', [['revue', isPublished() ? 'État de publication' : 'Revue de publication'], ['supports', 'Visuel et supports']]];
    case 'deroulement':
      return ['Participation', [
        ['participants', 'Participants'],
        ...(model().terrain ? [['jeu', 'Suivi du jeu']] : []),
        ['provisoire', 'Bilan provisoire'],
      ]];
    case 'cloture':
      return ['Clôture', [
        ['population', 'Participations'],
        ...(isClosed() ? [['tirage', 'Tirage'], ['gains', 'Gains et fin']] : []),
      ]];
    case 'fin':
    case 'archive':
      return ['Bilan', [['rapport', 'Rapport'], ['resultats', 'Résultats'], ['gains-historique', 'Dossiers de gains']]];
  }
}

const dossierSections = [['infos', 'Informations'], ['messages', 'Communication'], ['historique', 'Historique et documents']];
const cover = () => `../visuels-de-repli/${model().cover}.webp`;
const period = () => state.publicationIssue ? '1–3 juin 2027' : edition.period;
const action = (label, cmd, style = 'primary') =>
  `<button type="button" class="${style === 'text' ? 'text-button' : 'button ' + style}" data-action="${cmd}">${label}</button>`;
const actions = (...buttons) => `<div class="action-row">${buttons.join('')}</div>`;
const open = (label, section, style) => action(label, `open:${section}`, style);
const read = (label, section) => action(label, `read:${section}`, 'text');
const command = (label, key) => isReader()
  ? `<p class="notice">Accès en lecture seule. La confirmation est réservée à un gestionnaire habilité.</p>`
  : actions(action(label, `confirm:${key}`));
const row = (title, description = '', trailing = '') => `
  <li class="row"><div><strong>${title}</strong>${description ? `<p>${description}</p>` : ''}</div>${trailing}</li>`;
const list = (rows, extra = '') => `<ul class="row-list ${extra}">${rows.join('')}</ul>`;
const mark = (label, tone = '') => `<span class="row-status" data-tone="${tone}">${label}</span>`;
const notice = (body, tone = '') => `<p class="notice" data-tone="${tone}">${body}</p>`;
const details = (label, body) => `<details class="fact-block"><summary>${label}</summary>${body}</details>`;
const stat = (label, count) => `<div class="stat"><dt>${label}</dt><dd>${count}</dd></div>`;
const stats = (...statsRows) => `<dl class="stats">${statsRows.map((entry) => stat(...entry)).join('')}</dl>`;
const task = (title, blurb, body) =>
  `<section class="task" aria-labelledby="task-title">
    <h3 id="task-title" tabindex="-1">${title}</h3>
    ${blurb ? `<p>${blurb}</p>` : ''}
    ${body}
  </section>`;

function participationLinks(withReport = !isTerminal()) {
  if (!hasParticipation()) return '';
  return actions(
    read(isPublished() ? 'Consulter les inscriptions' : 'Consulter les participants', 'participants'),
    model().terrain ? read('Consulter les validations', 'validations') : '',
    hasEvents() ? read('Voir les événements récents', 'evenements') : '',
    withReport ? read('Consulter le bilan provisoire', 'provisoire') : '',
  );
}

function stageList(current, suffix) {
  return `<ol class="stages" aria-label="Étapes de l’animation ${suffix}">
    ${stages.map((step, index) => {
      const stateName = index < current ? 'done' : index === current ? 'current' : 'upcoming';
      const hint = { done: 'effectuée', current: 'en cours', upcoming: 'à venir' }[stateName];
      return `<li class="stage" data-state="${stateName}" ${index === current ? 'aria-current="step"' : ''}>
        <span class="stage-marker" aria-hidden="true">${index < current ? '✓' : index + 1}</span>
        <span>${step.label}<span class="sr-only">, ${hint}</span></span>
      </li>`;
    }).join('')}
  </ol>`;
}

function renderRecord() {
  const [label, tone, extra] = condition();
  const current = stepIndex();
  id('record').innerHTML = `
    <nav class="breadcrumbs" aria-label="Retour à la liste">
      <button type="button" class="crumb-link" data-action="list">← ${state.phase === 'archive' ? 'Mes archives' : 'Animations'}</button>
    </nav>
    <header class="record-heading">
      <img class="cover" src="${cover()}" width="96" height="86" alt="">
      <div class="identity">
        <h1>${model().title}</h1>
        <p class="record-meta">${model().label} <span class="dot" aria-hidden="true">·</span> ${edition.commune} <span class="dot before-period" aria-hidden="true">·</span> <span class="period">${period()}</span></p>
      </div>
      <div class="record-status">
        <span class="condition" data-tone="${tone}">${label}</span>
        ${extra ? `<small>${extra}</small>` : ''}
      </div>
    </header>
    <div class="milestones">
      <div class="milestones-desktop">${stageList(current, 'sur ordinateur')}</div>
      <details class="milestones-mobile">
        <summary>Étape ${current + 1} sur ${stages.length} · <strong>${stages[current].label}</strong></summary>
        ${stageList(current, 'sur petit écran')}
      </details>
    </div>
    <nav class="main-nav" aria-label="Rubriques de l’édition">
      ${Object.entries({ overview: 'Vue d’ensemble', context: context()[0], dossier: 'Dossier' }).map(([key, title]) =>
        `<button type="button" class="nav-item" data-action="area:${key}" ${state.area === key ? 'aria-current="page"' : ''}>${title}</button>`).join('')}
    </nav>`;
}

function overviewContent() {
  const m = model();
  const facts = {
    preparation: [
      row('Configuration', m.preparation),
      ...(m.terrain ? [row('Commerces et terrain', m.terrain)] : []),
      row('Lots', `${m.dotation} · 2 exemplaires`),
    ],
    review: [
      row('Période de jeu', period()),
      row('Diffusion', 'Visuel, flyer et QR consultables'),
      row('Contrôle obligatoire', state.publicationIssue ? 'Date de fin passée' : 'Prêt pour la publication'),
    ],
    published: [
      row('Fiche publique', `Visible depuis le ${edition.published}`),
      row('Inscriptions', 'Ouvertes'),
      row('Début du jeu', edition.start),
    ],
    live: [
      row('Participants inscrits', `${m.enrolled} personnes`),
      row('Participants qualifiés', `${m.qualified} personnes`),
      row(m.measure, `${m.volume}`),
    ],
    closure: [
      row('Fin prévue', edition.end),
      row('Qualification', m.rule),
      row('Population du tirage', 'En attente de la clôture confirmée'),
    ],
    closed: [
      row('Clôture confirmée', edition.closed),
      row('Population figée', `${m.qualified} personnes éligibles`),
      row('Dotation', `2 ${m.dotation.toLowerCase()}`),
    ],
    final: [
      row('Édition terminée', edition.finished),
      row('Gains traités', '2 dossiers résolus'),
      row('Bilan', `${m.enrolled} inscrits · ${m.qualified} qualifiés`),
    ],
    archive: [
      row('Archivée le', edition.archived),
      row('Bilan définitif', 'Rapport et résultats'),
      row('Pièces conservées', 'Documents et historique dans Dossier'),
    ],
  };
  switch (state.phase) {
    case 'preparation':
      return ['Préparer l’édition', 'Le brouillon est prêt pour la revue',
        'Ouvrez la revue pour vérifier les éléments requis et la présentation publique.', open('Vérifier la publication', 'publication'), facts.preparation];
    case 'publication':
      if (isPublished()) return ['Avant le début du jeu', 'La fiche est en ligne',
        'Retrouvez le flyer, le lien et le QR à partager avec le public.', open('Ouvrir les supports', 'supports'), facts.published,
        read('Consulter les inscriptions', 'participants')];
      return ['Mettre l’édition en ligne', state.publicationIssue ? 'La période est à corriger' : 'La revue est prête',
        state.publicationIssue ? 'Ouvrez la revue pour retrouver le contrôle et son accès à la correction.' : 'Relisez la fiche publique et les contrôles avant de publier.',
        open('Ouvrir la revue', 'revue'), facts.review];
    case 'deroulement':
      return ['Suivre le déroulement', 'Ouvrir un dossier de participation',
        'Retrouvez la qualification et les éléments du parcours de chaque personne.', open('Consulter les participants', 'participants'), facts.live];
    case 'cloture':
      if (state.scenario === 'gel') return ['Clôturer les participations', 'La population est en cours de gel',
        'Le tirage devient accessible après confirmation du gel.', open('Voir l’état de la clôture', 'population'), facts.closure];
      if (!isClosed()) return ['Clôturer les participations', 'La clôture reste à confirmer',
        'Vérifiez la population et les effets de la fermeture avant de confirmer.', open('Vérifier la clôture', 'population'), facts.closure];
      if (state.scenario === 'figee') return ['Traiter la clôture', 'La population est figée',
        'Vérifiez les personnes éligibles et les lots disponibles avant d’attribuer les gains.', open('Préparer le tirage', 'tirage'), facts.closed];
      if (state.scenario === 'remises') return ['Traiter la clôture', 'Des gains restent à traiter',
        'Ouvrez les dossiers pour enregistrer ou vérifier chaque remise.', open('Voir les dossiers de gains', 'gains'), facts.closed];
      return ['Traiter la clôture', 'Les dossiers sont résolus',
        'Relisez le contrôle de fin avant de terminer l’édition.', open('Vérifier la fin', 'gains'), facts.closed];
    case 'fin':
      return ['Consulter le bilan définitif', 'Le bilan est disponible',
        'Retrouvez les résultats et le rapport à partager.', open('Ouvrir le bilan', 'rapport'), facts.final,
        isReader() ? '' : action('Archiver l’animation', 'confirm:archive', 'text')];
    case 'archive':
      return ['Retrouver l’édition archivée', 'Le bilan et les pièces restent consultables',
        'Retrouvez cette édition depuis Animations → Mes archives.', open('Consulter le bilan', 'rapport'), facts.archive,
        isReader() ? '' : action('Préparer une nouvelle édition', 'clone', 'text')];
  }
}

function renderOverview() {
  const [heading, title, copy, next, facts, secondary = ''] = overviewContent();
  return `<section class="workspace" aria-labelledby="workspace-title">
    <header class="workspace-header"><h2 id="workspace-title" tabindex="-1">${heading}</h2></header>
    <div class="overview">
      <div class="priority">
        <h3>${title}</h3><p>${copy}</p>
        ${actions(next, secondary)}
      </div>
      ${list(facts, 'quick-list')}
    </div>
    ${state.phase === 'cloture' ? `<div class="review-access"><h3>Suivi de l’édition</h3>${participationLinks()}</div>` : ''}
  </section>`;
}

function preparationTask(section) {
  const m = model();
  switch (section) {
    case 'configuration':
      return task('Configuration', m.preparation,
        list([row('Période de jeu', period(), state.publicationIssue ? mark('Échue', 'attention') : ''),
          row('Règlement', m.rule, mark('Enregistré', 'ok'))]) +
        details('Contrôles de préparation', list([
          row('Période de jeu', period(), state.publicationIssue ? mark('À corriger', 'attention') : mark('Vérifiée', 'ok')),
          ...(m.terrain ? [row('Commerces et terrain', m.terrain, mark('Vérifiés', 'ok'))] : []),
          row('Dotation', `${m.dotation} · 2 exemplaires`, mark('Prête', 'ok')),
          row('Visuel', 'Illustration du modèle sélectionnée', mark('Facultatif')),
        ])) +
        details('Objectifs et contact', '<p>Objectif de l’édition · 100 participants inscrits. Contact public · Service animations.</p>') +
        (state.publicationIssue ? command('Corriger les dates', 'dates') :
          actions(open('Vérifier la publication', 'publication'))));
    case 'terrain':
      return task(m.terrainTitle, m.terrain,
        details('Invitations et accords', list([
          row('Maison du marché', 'Accord enregistré', mark('Acceptée', 'ok')),
          row('Atelier du village', 'Accord enregistré', mark('Acceptée', 'ok')),
        ])) +
        details('Préparation terrain', `<p>${m.terrain}</p>`) +
        actions(open('Revoir la configuration', 'configuration', 'secondary')));
    case 'lots':
      return task('Lots', `${m.dotation} · 2 exemplaires prévus.`,
        list(m.prizes.map((prize) => row(prize, '1 exemplaire', mark(m.dotation === 'Coffrets' ? 'Réservé' : 'Prêt', 'ok')))) +
        actions(open('Vérifier la publication', 'publication')));
  }
}

function publicationTask(section) {
  const m = model();
  if (section === 'supports') return task('Visuel et supports', 'Ces éléments servent à présenter et faire connaître l’édition.',
    list([
      row('Visuel de l’animation', 'Illustration du modèle sélectionnée', action('Voir le visuel', 'public-preview', 'text')),
      row('Flyer', 'Présentation, dates et QR de diffusion', action('Aperçu du flyer', 'flyer', 'text')),
      row('Lien et QR de diffusion', isPublished() ? 'La fiche publique est accessible.' : 'Le lien public devient accessible à la mise en ligne.'),
    ]));
  if (isPublished()) return task('État de publication', `Mise en ligne confirmée le ${edition.published}.`,
    list([row('Fiche visible dans Live', 'Lien prêt à partager', mark('En ligne', 'ok')),
      row('Inscriptions', 'Accessibles sur la fiche publique', mark('Ouvertes', 'ok')),
      row('Jeu et validations', `Ouverture prévue le ${edition.start}`, mark('À venir'))]) +
    actions(open('Ouvrir les supports', 'supports'), read('Consulter les inscriptions', 'participants')));
  return task('Revue de publication', 'Vérifiez les conditions de mise en ligne et les informations destinées aux habitants.',
    list([
      row('Période', period(), state.publicationIssue
        ? open('Corriger les dates', 'config-correction', 'text') : mark('Vérifiée', 'ok')),
      row('Règlement', m.rule, mark('Vérifié', 'ok')),
      ...(m.terrain ? [row('Commerces et terrain', m.terrain, mark('Vérifiés', 'ok'))] : []),
      row('Dotation', `${m.dotation} · 2 exemplaires`, mark('Vérifiée', 'ok')),
    ]) +
    (state.publicationIssue ? notice('La date de fin est passée. Fixez la nouvelle période avant de publier.', 'attention') : command('Publier l’animation', 'publish')) +
    actions(action('Aperçu de la fiche publique', 'public-preview', 'text'),
      open('Retour à la préparation', 'config-correction', 'text')));
}

function participantRows(search = '', qualification = 'all') {
  const normalized = search.trim().toLocaleLowerCase('fr');
  const rows = edition.people.map((person, index) => ({ person, index, qualified: index !== 1 }));
  const matches = rows.filter(({ person, qualified }) =>
    person.toLocaleLowerCase('fr').includes(normalized) &&
    (qualification === 'all' || (qualification === 'qualified' ? qualified : !qualified)));
  if (matches.length === 0) return '<p class="result-note">Aucun dossier dans cet extrait.</p>';
  return list(matches.map(({ person, index, qualified }) =>
    row(person, isPublished() ? 'Inscription enregistrée' : `${qualified ? 'Qualifié' : 'En attente'} · ${model().progress[index]}`,
      action('Ouvrir le dossier', `person:${index}`, 'text'))));
}

function participantsTask(section) {
  const m = model();
  if (section === 'participants') return task(isPublished() ? 'Inscriptions' : 'Participants',
    isPublished() ? `Inscriptions ouvertes · Début du jeu le ${edition.start}.` : m.rule,
    (isPublished() ? stats(['Inscrits', figures().enrolled]) : stats(['Inscrits', m.enrolled], ['Qualifiés', m.qualified], [m.measure, m.volume])) +
    `<div class="results">
      <div class="results-tools">
        <div><label for="participant-search">Rechercher dans l’extrait</label><input id="participant-search" type="search" placeholder="Nom du participant" autocomplete="off"></div>
        ${isPublished() ? '' : `<div><label for="participant-filter">Qualification</label><select id="participant-filter">
          <option value="all">Tous les dossiers</option><option value="qualified">Qualifiés</option><option value="waiting">En attente</option>
        </select></div>`}
      </div>
      <div id="participant-results" aria-live="polite">${participantRows()}</div>
    </div>`);
  if (section === 'jeu') return task('Suivi du jeu', m.followup,
    list([row(m.measure, `${m.volume} au total`, read('Consulter les validations', 'validations')),
      ...(hasEvents() ? [row('Événements récents', 'Activité du jeu, dates et résultats', read('Ouvrir les événements', 'evenements'))] : [])]) +
    details('Incidents', '<p>Aucun incident actif dans cette édition.</p>'));
  return reportTask('provisoire');
}

function closureTask(section) {
  const m = model();
  if (section === 'population') {
    if (state.scenario === 'gel') return task('Gel de la population en cours', 'La clôture a été engagée et le serveur prépare la liste définitive.',
      notice('Les éligibles définitifs seront affichés après confirmation du gel.', 'attention') +
      actions(action('Relire l’état du gel', 'read-freeze')));
    if (isClosed()) return task('Participations clôturées', `Clôture effective le ${edition.closed}. ${m.rule}`,
      stats(['Inscrits', m.enrolled], ['Éligibles figés', m.qualified], ['Hors tirage', m.enrolled - m.qualified]) +
      actions(open(state.scenario === 'figee' ? 'Préparer le tirage' : 'Voir le résultat du tirage', 'tirage')));
    return task('Vérifier la clôture', `Fin prévue le ${edition.end} (heure de Paris).`,
      stats(['Inscrits', m.enrolled], ['Qualifiés au dernier relevé', m.qualified], ['Hors tirage au dernier relevé', m.enrolled - m.qualified]) +
      details('Critère de qualification', `<p>${m.rule}</p>`) +
      notice('La clôture met fin aux participations et aux validations applicables. Elle fige la population du tirage.') +
      command('Clôturer les participations', 'close'));
  }
  if (section === 'tirage') {
    if (state.scenario === 'figee') return task('Préparer le tirage', 'Relisez la population figée et la dotation avant d’attribuer les gains.',
      stats(['Personnes éligibles', m.qualified], ['Exemplaires disponibles', 2], ['Attributions possibles', 2]) +
      list(m.prizes.map((prize) => row(prize, `${m.dotation} · 1 exemplaire`))) +
      command('Lancer le tirage', 'draw') +
      details('Date annoncée et population', `<p>Tirage annoncé le 22 juin 2027. ${m.rule}</p>`));
    return task('Tirage confirmé', `Attributions confirmées le ${edition.drawn}.`,
      list(m.prizes.map((prize, index) => row(prize, edition.people[index === 0 ? 0 : 2]))) +
      actions(open('Ouvrir les dossiers de gains', 'gains')));
  }
  if (state.scenario === 'figee') return task('Gains et fin', 'Les deux exemplaires sont en attente d’attribution.',
    notice('Le contrôle des dossiers se poursuit après la confirmation du tirage.') +
    actions(open('Préparer le tirage', 'tirage')));
  const disposition = {
    'Coffrets': ['Envoi confirmé · réception à attester', 'Attester la réception'],
    'Bons numériques': ['Bon émis · retrait à vérifier', 'Consulter le bon'],
    'Lots externes': ['Remise à déclarer', 'Déclarer la remise'],
  }[m.dotation];
  return task('Gains et fin', state.scenario === 'resolue' ? 'Le contrôle de fin confirme la résolution des deux dossiers.' : 'Retrouvez la preuve attendue dans chaque dossier.',
    '<h4 class="task-label">Gains et remises</h4>' +
    list(m.prizes.map((prize, index) => {
      const done = state.resolved.has(index);
      return row(prize, `${edition.people[index === 0 ? 0 : 2]} · ${done ? 'Dossier résolu' : disposition[0]}`,
        done ? mark('Traité', 'ok') : isReader() ? mark('À vérifier', 'attention') :
          action(disposition[1], m.dotation === 'Bons numériques' ? `coupon:${index}` : `confirm:prize:${index}`, 'text'));
    })) +
    (state.scenario === 'resolue' ? command('Terminer l’animation', 'finish') :
      notice(`${2 - state.resolved.size} dossier${state.resolved.size === 0 ? 's' : ''} à traiter avant de terminer l’édition.`, 'attention')) +
    details('Contrôles de fin et dossiers', list([
      row('Attributions confirmées', '2 dossiers de gains'),
      row('Dossiers résolus', `${state.resolved.size} sur 2`),
      row('Unités sans gagnant', '0'),
    ])));
}

function reportTask(section) {
  const m = model();
  const { enrolled, qualified, volume } = figures();
  if (section === 'rapport') return task('Rapport de l’édition', `Bilan définitif · ${edition.period} · ${edition.commune}.`,
    stats(['Inscrits', m.enrolled], ['Qualifiés', m.qualified], ['Dossiers de gains résolus', 2]) +
    actions(action('Aperçu du rapport PDF', 'report'), open('Voir les résultats', 'resultats', 'secondary')));
  if (section === 'resultats' || section === 'provisoire') {
    const reportTitle = section === 'provisoire' ? 'Bilan provisoire' : 'Résultats';
    const description = isClosed()
      ? 'Les éligibles sont figés. Le suivi du tirage et des remises continue jusqu’à la fin de l’édition.'
      : `${isTerminal() ? 'Bilan définitif' : 'Dernier relevé disponible'} · ${edition.commune} · ${period()}.`;
    return task(reportTitle, description,
      stats(['Inscrits', enrolled], ['Qualifiés', qualified ?? 'En attente'], [m.measure, volume]) +
      actions(action('Aperçu du rapport PDF', 'report', 'secondary'),
        action('Aperçu du PDF avec annexes internes', 'report-internal', 'secondary'),
        action('Exporter l’extrait CSV', 'export', 'secondary')) +
      details('Progression et satisfaction', list([
        row('Participation', `${enrolled} inscriptions au dernier relevé`),
        row('Satisfaction', isPublished() ? 'Collecte à venir' : '4,6 sur 5 · 12 réponses'),
      ])) +
      details('Objectifs', list([row('Objectif d’inscriptions', `${enrolled} sur 100 inscrits`)])) +
      details('Origine des inscriptions', list([
        row('Affiche mairie', '6 inscriptions attribuées'),
        row('Lettre communale', '3 inscriptions attribuées'),
        row('Couverture', `9 inscriptions attribuées sur ${enrolled}`),
      ])) +
      details('Commentaires des participants', isPublished() ? '<p>Collecte à venir.</p>' : list([
        row('Note de 5 sur 5', '« Le parcours était facile à suivre. »'),
        row('Note de 4 sur 5', '« Ajouter les horaires des commerces sur le flyer. »'),
      ])) +
      details('Comparaison des éditions', list([row('Édition de juin 2026', '98 inscrits sur une période comparable')])) +
      (m.terrain && !isPublished() ? details('Activité des commerces', list([row('Passages validés', 'Maison du marché · 17 passages dans cet extrait')])) : '') +
      (m.dotation === 'Coffrets' ? details('Coffrets', list([row('Suivi de la dotation', `2 Coffrets réservés · ${isTerminal() ? 'dossiers résolus' : 'état des envois et de la consommation dans les gains'}`)])) : '') +
      (isTerminal() ? participationLinks(false) : ''));
  }
  return task('Dossiers de gains', `Tirage confirmé le ${edition.drawn}.`,
    details('État du tirage', list([row('Attributions confirmées', `2 bénéficiaires parmi ${m.qualified} éligibles figés`)])) +
    list(m.prizes.map((prize, index) => row(prize, `${edition.people[index === 0 ? 0 : 2]} · Dossier résolu`,
      action('Consulter le dossier', `gain:${index}`, 'text')))) +
    details('Historique des remises', '<p>Consultez les preuves de résolution et les décisions reconnues pour cette édition.</p>'));
}

function readingTask(section) {
  const m = model();
  if (section === 'participants') return participantsTask(section);
  if (section === 'provisoire') return reportTask(section);
  if (section === 'revue-cloture') return task('Vérifier la clôture',
    `Fin prévue le ${edition.end} (heure de Paris).`,
    list([row('Critère de qualification', m.rule), row('Fermeture', 'Les participations et validations applicables prennent fin. La population est figée.')]) +
    notice('La disponibilité d’une clôture anticipée dépend du jeu et des capacités reçues.'));
  if (section === 'evenements') return task('Événements récents', 'Activité de cette édition · Heure de Paris.',
    list(isPublished() ? [row('Publication confirmée', edition.published, mark('En ligne', 'ok'))] : [
      row(m.terrain ? 'Validation enregistrée' : 'Inscription enregistrée', '15 juin à 11 h 42', mark('Confirmée', 'ok')),
      row('Inscription enregistrée', '15 juin à 10 h 15', mark('Confirmée', 'ok')),
    ]));
  return task('Validations', isTerminal() ? 'Historique des preuves consultables.' : 'Passages et preuves disponibles pour cette édition.',
    (isPublished() ? notice('Les validations du jeu sont prévues à partir du démarrage.') :
      list(validationExcerpt.map(([person, merchant, date], index) =>
        row(person, `${merchant} · ${date} · Validée`, action('Voir la preuve', `preuve:${index}`, 'text')))) +
      actions(action('Exporter l’extrait des validations', 'export:validations', 'secondary'))) +
    (isClosed() && !m.freeze ? notice('La population est figée. Un gestionnaire habilité peut signaler une anomalie sur une preuve.') : ''));
}

function dossierTask(section) {
  const m = model();
  if (section === 'infos') return task('Informations', `${m.label} · ${edition.commune}.`,
    details('Dates, inscriptions et capacité', list([
      row('Période de jeu', `${period()} · Heure de Paris`),
      row('Inscriptions', isTerminal() || isClosed() ? 'Fermées' : state.phase === 'cloture' ? 'Échéance passée · état à vérifier'
        : hasParticipation() ? 'Ouvertes · capacité de 150' : 'Ouverture configurée à la publication · capacité de 150'),
    ]) + (state.phase === 'deroulement' ? actions(read('Vérifier la clôture', 'revue-cloture')) : '')) +
    details('Contact public', '<p>Service animations. La fiche de réglage présente les interventions encore autorisées.</p>') +
    details('Règles et configuration', `<p>${m.rule}</p>`) +
    (m.terrain ? details('Accords et préparation terrain', `<p>${m.terrain}</p>`) : '') +
    (!isClosed() && !isTerminal() ? details('Annonce du tirage', '<p>Date annoncée au public · 22 juin 2027.</p>') : '') +
    (hasParticipation() ? details('Suivi des participations', participationLinks()) : '') +
    (isTerminal() ? notice('Configuration de l’édition en lecture seule.') : ''));
  if (section === 'messages') {
    if (state.phase === 'preparation' || state.phase === 'publication' && !isPublished()) return task('Communication',
      'Préparez vos contenus avant la mise en ligne.',
      (isReader() ? '' : details('Actualités', '<p>Les brouillons d’actualités sont réservés aux gestionnaires habilités.</p>')) +
      details('Messages à préparer', '<p>Les campagnes dépendent du module actif et des permissions.</p>'));
    return task('Communication', 'Retrouvez les échanges et les contenus liés à cette édition.',
      details('Messages habitants', list([
        row('Horaires et accès', 'Camille D. · question sur le lieu de retrait', mark('À traiter', 'attention')),
        row('Inscription', 'Noa M. · confirmation retrouvée', mark('Répondu', 'ok')),
      ]) + '<p>Les échanges accessibles et les réponses autorisées dépendent du fil, des droits et de sa période de conservation.</p>') +
      (isTerminal() ? '' : details('Messages aux participants', list([row('Rappel de l’édition', 'Campagne · suivi de programmation et d’envoi')])) +
        (isReader() ? '' : details('Actualités', list([row('Les dates du jeu', 'Actualité liée à cette édition')])))));
  }
  const history = [];
  if (isPublished() || stepIndex() >= 2) history.push(row('Publication confirmée', edition.published));
  if (isClosed() || isTerminal()) history.push(row('Clôture confirmée', edition.closed));
  if (isTerminal()) history.push(row('Bilan définitif disponible', edition.finished));
  if (state.phase === 'archive') history.push(row('Archivage confirmé', edition.archived));
  return task('Historique et documents', isTerminal() ? 'Retrouvez les décisions et les pièces de cette édition.' : 'Consultez les pièces enregistrées et les actions confirmées.',
    (history.length ? list(history.reverse()) : notice('Le dossier contient la configuration enregistrée du brouillon.')) +
    (hasParticipation() ? details('Publication et reçu', list([row('Mise en ligne confirmée', edition.published, mark(state.phase === 'archive' ? 'Archivée' : 'Reçu conservé'))])) : '') +
    (hasParticipation() ? details('Historique des actions', list([
      row('Publication confirmée', `${edition.published} · par l’organisateur`),
      ...(isClosed() || isTerminal() ? [row('Clôture confirmée', `${edition.closed} · par l’organisateur`)] : []),
      ...(isTerminal() ? [row('Fin confirmée', `${edition.finished} · par l’organisateur`)] : []),
    ])) : '') +
    details('Documents', `<p>Règlement de l’édition et ${isTerminal() ? 'rapport définitif et pièces autorisées.' : 'versions enregistrées.'}</p>`) +
    details('Visuel, flyer et liens QR', list([
      row('Visuel de l’animation', 'Image enregistrée pour l’édition', action('Aperçu du visuel', 'visual-preview', 'text')),
      row('Flyer', 'Support et version de l’édition', action('Aperçu du flyer', 'flyer', 'text')),
      row('Liens et QR de diffusion', 'Supports distincts pour l’affiche et la lettre communales'),
    ])) +
    (isTerminal() ? actions(open('Ouvrir le rapport', 'rapport', 'secondary')) : ''));
}

const taskByPhase = {
  preparation: preparationTask,
  publication: publicationTask,
  deroulement: participantsTask,
  cloture: closureTask,
  fin: reportTask,
  archive: reportTask,
};

const validationExcerpt = [
  [edition.people[0], 'Maison du marché', '15 juin à 11 h 42'],
  [edition.people[2], 'Atelier du village', '14 juin à 16 h 10'],
];

function renderWorkspace() {
  if (state.area === 'overview') {
    id('work').innerHTML = renderOverview();
    return;
  }
  const [title, sections] = state.area === 'dossier' ? ['Dossier', dossierSections] : context();
  const selected = sections.find(([key]) => key === state.section) ?? sections[0];
  state.section = selected[0];
  const sectionButtons = sections.map(([key, label]) =>
    `<button type="button" data-action="section:${key}" ${key === state.section ? 'aria-current="page"' : ''}>${label}</button>`).join('');
  const renderTask = state.area === 'dossier' ? dossierTask : taskByPhase[state.phase];
  const content = state.reading
    ? `<div class="reading-pane"><div class="reading-return">
      ${action('← Revenir à la vue précédente', 'back-reading', 'text')}
      </div>${readingTask(state.reading.key)}</div>`
    : renderTask(state.section);
  id('work').innerHTML = `
    <section class="workspace" aria-labelledby="workspace-title">
      <h2 class="sr-only" id="workspace-title">${title}</h2>
      <div class="workspace-body">
        <nav class="local-nav desktop" aria-label="Dans ${title}">${sectionButtons}</nav>
        <details class="subnav-mobile">
          <summary>Vue · ${selected[1]}</summary>
          <nav class="local-nav" aria-label="Dans ${title} sur petit écran">${sectionButtons}</nav>
        </details>
        ${content}
      </div>
    </section>`;
}

function updateReviewControls() {
  const choices = reviewOptions();
  modelSelect.value = state.model;
  phaseSelect.value = state.phase;
  roleSelect.value = state.role;
  id('scenario-field').hidden = !choices.length;
  scenarioSelect.innerHTML = choices.map(([key, label]) => `<option value="${key}">${label}</option>`).join('');
  if (choices.length) scenarioSelect.value = state.scenario;
  const hash = new URLSearchParams({ modele: state.model, etape: state.phase });
  if (state.scenario) hash.set('situation', state.scenario);
  if (isReader()) hash.set('acces', 'lecture');
  history.replaceState(null, '', '#' + hash);
}

function render() {
  renderRecord();
  renderWorkspace();
}

function focusWork(announcement = '') {
  (id('task-title') ?? id('workspace-title')).focus();
  if (announcement) id('feedback').textContent = announcement;
}

function goArea(area, section = '') {
  state.reading = null;
  state.area = area;
  state.section = section;
  render();
  focusWork();
}

function goPhase(phase, scenario, section, announcement) {
  state.reading = null;
  state.phase = phase;
  chooseScenario(scenario);
  state.area = section ? 'context' : 'overview';
  state.section = section ?? '';
  updateReviewControls();
  render();
  focusWork(announcement);
}

function openSection(key) {
  if (key === 'publication') {
    goPhase('publication', state.publicationIssue ? 'bloquee' : 'revue', 'revue');
  } else if (key === 'config-correction') {
    goPhase('preparation', '', 'configuration');
  } else if (context()[1].some(([section]) => section === key)) {
    goArea('context', key);
  }
}

function goReading(key, trigger) {
  state.reading = { key, area: state.area, section: state.section, action: trigger.dataset.action };
  state.area = 'dossier';
  state.section = 'infos';
  render();
  focusWork();
}

function closeReading() {
  const previous = state.reading;
  goArea(previous.area, previous.section);
  const controls = Array.from(id('work').querySelectorAll('[data-action]'));
  const original = controls.find((button) => button.dataset.action === previous.action);
  if (!original) return;
  const enclosing = original.closest('details');
  if (enclosing) enclosing.open = true;
  original.focus();
}

let dialogTrigger;
function showDialog(title, body, primary = '') {
  dialogTrigger = document.activeElement;
  id('dialog-content').innerHTML = `<h2 id="dialog-title">${title}</h2>${body}
    ${actions(`<button class="button secondary" value="dismiss" formnovalidate autofocus>${primary ? 'Annuler' : 'Fermer'}</button>`, primary)}
  `;
  dialog.showModal();
}

dialog.addEventListener('close', () => {
  if (dialogTrigger?.isConnected) dialogTrigger.focus();
});

const confirmations = {
  dates: ['Corriger les dates', () => `Nouvelle période · ${edition.period}. La revue de publication sera actualisée après enregistrement.`, 'Enregistrer et revenir à la revue'],
  publish: ['Publier l’animation', () => `La fiche deviendra visible dans Live. Les inscriptions ouvriront à la publication. Le jeu est prévu le ${edition.start}.`, 'Confirmer la publication'],
  close: ['Clôturer les participations', () => 'La fermeture arrête les participations et validations applicables et fige les éligibles. La fiche indiquera la suite après confirmation.', 'Confirmer la clôture'],
  draw: ['Confirmer le tirage', () => `Deux exemplaires seront attribués parmi ${model().qualified} personnes éligibles. Le résultat donnera accès aux dossiers de gains.`, 'Confirmer le tirage'],
  finish: ['Terminer l’animation', () => 'Les dossiers sont résolus. Cette décision rend le bilan définitif et passe la gestion de l’édition en lecture seule.', 'Confirmer la fin'],
  archive: ['Archiver l’animation', () => 'L’édition quittera les listes actives et les vues de l’animation dans Live. Le bilan et l’historique seront accessibles depuis Mes archives.', 'Confirmer l’archivage'],
};

const confirmationCheck = (label) =>
  `<label class="confirm-check"><input type="checkbox" required>${label}</label>`;

function requestConfirmation(key, index) {
  if (isReader()) return;
  if (key === 'prize') {
    const prize = model().prizes[index];
    if (!prize) return;
    const coffret = model().dotation === 'Coffrets';
    const label = coffret ? 'Attester la réception' : 'Déclarer la remise';
    const person = edition.people[index === '0' ? 0 : 2];
    showDialog(label, `<p>${prize} · ${person}</p>
      <label class="confirm-field">Motif ou précisions<textarea required minlength="3" maxlength="2000" rows="2"></textarea></label>
      ${confirmationCheck(coffret ? 'J’atteste la réception du Coffret.' : 'J’atteste la remise effective du lot.')}`,
      action(coffret ? 'Confirmer la réception' : 'Confirmer la remise', `execute:${key}:${index}`));
    return;
  }
  const [title, body, button] = confirmations[key];
  const check = { finish: 'Je confirme la fin de l’animation.', archive: 'Je confirme l’archivage de cette édition.' }[key];
  showDialog(title, `<p>${body()}</p>${check ? confirmationCheck(check) : ''}`, action(button, `execute:${key}`));
}

function resolvePrize(index) {
  state.resolved.add(Number(index));
  if (state.resolved.size === model().prizes.length) {
    goPhase('cloture', 'resolue', 'gains', 'Les deux dossiers sont résolus.');
    return;
  }
  renderWorkspace();
  focusWork('Dossier mis à jour.');
}

function execute(key, index) {
  if (isReader() || !id('dialog-content').reportValidity()) return;
  dialog.close();
  switch (key) {
    case 'dates': goPhase('publication', 'revue', 'revue', 'Dates enregistrées. La revue a été actualisée.'); break;
    case 'publish': goPhase('publication', 'publiee', 'revue', 'Publication confirmée.'); break;
    case 'close':
      goPhase('cloture', model().freeze ? 'gel' : 'figee', 'population',
        model().freeze ? 'Clôture engagée. Gel de la population en cours.' : 'Clôture confirmée. Population figée.');
      break;
    case 'draw': goPhase('cloture', 'remises', 'tirage', 'Tirage confirmé.'); break;
    case 'prize': resolvePrize(index); break;
    case 'finish': goPhase('fin', '', '', 'Animation terminée. Bilan définitif disponible.'); break;
    case 'archive': goPhase('archive', '', '', 'Archivage confirmé.'); break;
  }
}

function showPreview(key, index) {
  const m = model();
  switch (key) {
    case 'public-preview':
    case 'flyer':
      showDialog(key === 'flyer' ? 'Aperçu du flyer' : 'Aperçu de la fiche publique',
        `<img src="${cover()}" alt=""><p><strong>${m.title}</strong><br>${edition.commune} · ${period()}</p><p>${m.rule}</p>`);
      break;
    case 'visual-preview':
      showDialog('Visuel enregistré', `<img src="${cover()}" alt=""><p>${m.title}</p>`);
      break;
    case 'person':
      showDialog('Dossier de participation', `<p><strong>${edition.people[index]}</strong></p><p>${isPublished() ? 'Inscription enregistrée' : m.progress[index]}. ${m.rule}</p>`);
      break;
    case 'coupon':
      showDialog('Bon numérique', `<p>${m.prizes[index]} · Bon émis.</p><p>Le retrait est constaté à la consommation du bon par QR ou PIN.</p>`,
        action('Actualiser l’état du retrait', `execute:prize:${index}`));
      break;
    case 'report':
    case 'report-internal': {
      const { enrolled, qualified } = figures();
      const internal = key === 'report-internal';
      showDialog(internal ? 'Aperçu du rapport avec annexes internes' : 'Aperçu du rapport',
        `<p><strong>${m.title}</strong><br>${isTerminal() ? 'Bilan définitif' : 'Bilan provisoire'} · ${edition.period} · ${edition.commune}</p>` +
        list([row('Inscrits', enrolled), row('Qualifiés', qualified ?? 'En attente'),
          row('Gains', isTerminal() ? '2 dossiers résolus' : 'Situation au dernier relevé'),
          ...(internal ? [row('Annexes internes', 'Commentaires des participants et historique des actions autorisés')] : [])]));
      break;
    }
    case 'preuve': {
      const [person, merchant, date] = validationExcerpt[index];
      showDialog('Preuve de passage', list([row(person, merchant), row('Validation confirmée', `${date} · heure de Paris`)]));
      break;
    }
    case 'gain': {
      const resolution = { 'Lots externes': 'Remise déclarée', 'Bons numériques': 'Bon consommé', 'Coffrets': 'Réception attestée' }[m.dotation];
      showDialog('Dossier du gain', list([
        row(m.prizes[index], edition.people[index === '0' ? 0 : 2]),
        row('Attribution confirmée', edition.drawn),
        row(resolution, '24 juin 2027 à 15 h · preuve enregistrée'),
      ]));
      break;
    }
    case 'clone':
      showDialog('Préparer une nouvelle édition', `<p>${m.title} · ${m.label}</p>
        <p>La nouvelle préparation reprend les éléments réutilisables. Choisissez ses dates et revérifiez les conditions de publication et les accords applicables.</p>`);
      break;
    case 'list':
      showDialog(state.phase === 'archive' ? 'Mes archives' : 'Animations',
        list([row(m.title, `${edition.commune} · ${edition.period}`, mark(condition()[0]))]));
      break;
  }
}

function exportCsv(selection) {
  const m = model();
  const { enrolled, qualified, volume } = figures();
  const validation = selection === 'validations';
  const rows = validation ? [['participant', 'commerce', 'date', 'statut'], ...validationExcerpt.map(values => [...values, 'VALIDEE'])]
    : [['indicateur', 'valeur'], ['Inscrits', enrolled], ['Qualifiés', qualified ?? ''], [m.measure, volume]];
  const contents = '\uFEFF' + rows.map(row => row.join(';')).join('\r\n') + '\r\n';
  const url = URL.createObjectURL(new Blob([contents], { type: 'text/csv;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = validation ? 'extrait-validations-maquette.csv' : 'extrait-bilan-maquette.csv';
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

document.addEventListener('click', (event) => {
  const button = event.target.closest('[data-action]');
  if (!button) return;
  const [kind, key, index] = button.dataset.action.split(':');
  switch (kind) {
    case 'area': goArea(key); break;
    case 'section': goArea(state.area, key); break;
    case 'open': openSection(key); break;
    case 'read': goReading(key, button); break;
    case 'back-reading': closeReading(); break;
    case 'confirm': requestConfirmation(key, index); break;
    case 'execute': execute(key, index); break;
    case 'read-freeze': goPhase('cloture', 'figee', 'population', 'Gel confirmé. La population est figée.'); break;
    case 'export': exportCsv(key); break;
    default: showPreview(kind, key);
  }
});

function updateParticipantResults() {
  id('participant-results').innerHTML = participantRows(id('participant-search').value, id('participant-filter')?.value ?? 'all');
}

document.addEventListener('input', (event) => {
  if (event.target.id === 'participant-search') updateParticipantResults();
});

document.addEventListener('change', (event) => {
  if (event.target.id === 'participant-filter') updateParticipantResults();
});

modelSelect.innerHTML = Object.entries(models).map(([key, m]) => `<option value="${key}">${m.label}</option>`).join('');
phaseSelect.innerHTML = stages.map(({ id: key, review }) => `<option value="${key}">${review}</option>`).join('');
modelSelect.addEventListener('change', () => {
  state.reading = null;
  state.model = modelSelect.value;
  chooseScenario(state.scenario);
  if (state.area === 'context' && !context()[1].some(([key]) => key === state.section)) state.section = '';
  updateReviewControls();
  render();
});
phaseSelect.addEventListener('change', () => {
  state.reading = null;
  state.phase = phaseSelect.value;
  state.area = 'overview';
  state.section = '';
  state.publicationIssue = false;
  chooseScenario('');
  updateReviewControls();
  render();
});
scenarioSelect.addEventListener('change', () => {
  state.reading = null;
  chooseScenario(scenarioSelect.value);
  state.area = 'overview';
  state.section = '';
  updateReviewControls();
  render();
});
roleSelect.addEventListener('change', () => {
  state.role = roleSelect.value;
  updateReviewControls();
  render();
});

chooseScenario(params.get('situation'));
updateReviewControls();
render();
