const models = {
  passeport: {
    label: 'Passeport commerçant', title: 'Passeport des rues gourmandes', cover: 'passeport-commercant',
    rule: 'Valider une visite chez au moins 3 commerces distincts.',
    preparation: 'Seuil de 3 commerces · visite sans achat',
    terrainTitle: 'Accords et préparation des commerces', terrain: '4 accords confirmés pour 4 commerces invités.',
    followup: 'Les preuves sont regroupées par commerce dans chaque passeport. Plusieurs visites au même commerce comptent pour un seul commerce distinct.',
    measure: 'Passages validés', volume: 293, enrolled: 112, qualified: 84,
    progress: ['3 commerces sur 3', '2 commerces sur 3', '4 commerces sur 3'],
    prizes: ['Panier des commerçants', 'Atelier découverte'], dotation: 'Lots externes',
  },
  locale: {
    label: 'Tombola locale', title: 'La tombola des commerces', cover: 'tombola-locale',
    rule: 'Un premier achat validé chez un commerce participant ouvre une chance par personne.',
    preparation: 'Premier achat validé · consigne de caisse prête',
    terrainTitle: 'Accords et consignes de caisse', terrain: '5 commerces ont accepté les conditions de l’édition.',
    followup: 'Une personne peut avoir plusieurs achats validés et une seule chance au tirage.',
    measure: 'Achats validés', volume: 27, enrolled: 23, qualified: 18,
    progress: ['2 achats validés', 'Aucun achat validé', '1 achat validé'],
    prizes: ['Coffret Découverte', 'Coffret Gourmand'], dotation: 'Coffrets',
  },
  publique: {
    label: 'Tombola publique', title: 'Tombola de la fête du village', cover: 'tombola-publique',
    rule: 'Une inscription qualifiée donne une chance par adresse déclarée et par édition.',
    preparation: 'Inscription publique standard',
    measure: 'Demandes en attente', volume: 3, enrolled: 24, qualified: 21,
    progress: ['Inscription qualifiée', 'Ancienne demande en attente', 'Inscription qualifiée'],
    prizes: ['Bon du marché', 'Bon gourmand'], dotation: 'Bons numériques',
  },
  chasse: {
    label: 'Chasse au trésor commerçante', title: 'Sur la piste du trésor', cover: 'chasse-au-tresor-commercante',
    rule: 'Achever le parcours et apporter les preuves de passage requises.',
    preparation: 'Parcours importé · récit et missions relus',
    terrainTitle: 'Missions, étapes et QR des lieux', terrain: 'Missions acceptées et preuves de passage vérifiées. Les QR des lieux publics sont prêts à imprimer.',
    followup: 'Un récit achevé peut encore comporter une preuve obligatoire en attente. Le dossier indique l’étape concernée.',
    measure: 'Récits terminés', volume: 58, enrolled: 71, qualified: 46,
    progress: ['Parcours et preuves complets', 'Récit terminé · passage en attente', 'Parcours et preuves complets'],
    prizes: ['Panier découverte', 'Entrées au musée'], dotation: 'Lots externes',
  },
  prix: {
    label: 'Juste Prix Local', title: 'Devinez le prix du marché', cover: 'juste-prix-local',
    rule: 'Réussir le Juste Prix et le passage dans 3 commerces distincts.',
    preparation: 'Seuil de 3 commerces · 2 tentatives par produit',
    terrainTitle: 'Produits et références approuvés', terrain: '5 produits approuvés. Les prix de référence sont réservés aux personnes habilitées.',
    followup: 'Lire les produits réussis, les passages attendus et les tentatives épuisées. Le corrigé est accessible après la clôture selon les droits.',
    measure: 'Estimations réussies', volume: 181, enrolled: 76, qualified: 53,
    progress: ['3 produits et passages validés', '1 passage en attente', '4 produits et passages validés'],
    prizes: ['Panier de saison', 'Atelier au marché'], dotation: 'Lots externes', freeze: true,
  },
  vitrines: {
    label: 'Jeu des vitrines', title: 'Les vitrines aux intrus', cover: 'jeu-des-vitrines',
    rule: 'Résoudre les défis dans au moins 4 vitrines distinctes.',
    preparation: 'Seuil de 4 vitrines · 2 tentatives par vitrine',
    terrainTitle: 'Défis, installations et contrôles', terrain: '6 défis approuvés, 6 installations attestées et 6 contrôles terrain confirmés.',
    followup: 'Les dossiers indiquent les vitrines résolues, les passages requis et les incidents. Une reprise dépend des contrôles confirmés et de la période.',
    measure: 'Défis résolus', volume: 284, enrolled: 91, qualified: 59,
    progress: ['4 vitrines sur 4', '3 vitrines sur 4', '5 vitrines sur 4'],
    prizes: ['Goûter en famille', 'Carte cadeau librairie'], dotation: 'Lots externes', freeze: true,
  },
};

const stages = [
  { id: 'preparation', review: 'Préparation', label: 'Préparation' },
  { id: 'publication', review: 'Publication', label: 'Publication' },
  { id: 'deroulement', review: 'Déroulement', label: 'Déroulement' },
  { id: 'cloture', review: 'Clôture', label: 'Clôture' },
  { id: 'fin', review: 'Fin', label: 'Terminée' },
  { id: 'archive', review: 'Archivage', label: 'Archivée' },
];

const scenarioLabels = {
  publication: {
    revue: 'Revue prête',
    bloquee: 'Contrôle à corriger',
    publiee: 'Publiée avant le début',
  },
  cloture: {
    attendue: 'Clôture attendue',
    gel: 'Gel de la population en cours',
    figee: 'Clôturée · tirage à préparer',
    remises: 'Tirage confirmé · gains à traiter',
    resolue: 'Dossiers résolus',
  },
};

const edition = {
  commune: 'Latresne',
  period: '7–21 juin 2027',
  start: '7 juin 2027 à 9 h',
  end: '21 juin 2027 à 18 h',
  published: '4 juin 2027 à 10 h',
  closed: '21 juin 2027 à 18 h 04',
  drawn: '22 juin 2027 à 10 h 15',
  finished: '25 juin 2027 à 16 h',
  archived: '28 juin 2027 à 9 h 30',
  people: ['Camille D.', 'Sacha L.', 'Noa M.'],
};
