# Atelier Build2Grind : fabriquer un Short

Chaîne YouTube Build2Grind (Shorts finance perso, en français). Style « prompt short » :
9:16 1080x1920, 30 fps, 30 s, fond sombre, accent doré #FFC83C, Montserrat extra-gras,
compteur animé + courbe qui explose, révélation finale (flash, chiffre doré, étincelles),
sous-titres blancs à contour noir avec mots clés en doré, mention « Hypothèse : … non garanti.
Pas un conseil financier. », voix féminine française naturelle (Kokoro ff_siwis), sons synthétisés.
Structure : 0-3 s accroche, 3-8 s départ insignifiant, 8-18 s accélération, 18-24 s révélation,
24-30 s leçon en 2 lignes + bouton ABONNE-TOI + teaser du Short suivant.

## Préparer
    bash tools/setup.sh

## Fabriquer un Short « nom »
1. Copier `/home/claude/build/frames_abonnement.py` en `/home/claude/build/frames_<nom>.py` et l'adapter :
   chiffres calculés en code, CAPS (sous-titres), VO (voix : (début, fin, texte, version courte)),
   visuels des 5 scènes, entrée `frames3.VIDEOS["<nom>"] = dict(...)` avec un nom de fichier final
   sans caractères spéciaux. Helpers disponibles dans frames3.py (graph, header, outro, banknote,
   tint, flash, draw_caps…) et frames.py (text, glow_text, draw_sparks, fmt_eur…).
2. Vérifier quelques images clés (frame(t).save(...)) avant le rendu.
3. Rendu + sons : `cd /home/claude/build && python3 make3.py <nom>`
4. Voix : `cd /home/claude/vo && python3 -I vo3.py <nom>` → `/home/claude/build/out_<nom>/<final>.mp4`
   Vérifier qu'aucune phrase ne déborde sur la suivante (colonne end < début suivant).
5. Copier la vidéo dans `videos/<nom>.mp4`, le fichier frames_<nom>.py dans `tools/`, commit, push sur main.
   Lien public : https://raw.githubusercontent.com/hugox45x/build2grind-video/main/videos/<nom>.mp4
6. Metricool (blogId 6691027, fuseau Europe/Paris) : createScheduledPost avec ce lien en media,
   provider youtube, youtubeData {type: short, privacy: public, category: EDUCATION, madeForKids: false}.

## Suivi
- `state/done.txt` : une ligne par idée Buffer déjà transformée (id + titre + date).
- `audits/` : un audit court par semaine.
