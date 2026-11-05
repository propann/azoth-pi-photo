# Materiel et cablage

## Modules

| Role | Module | Interface |
| --- | --- | --- |
| Calcul | Raspberry Pi 3 Model B+ | SBC 64-bit, 1 Go |
| Affichage | Waveshare 4inch DSI LCD, 480 x 800 | DSI + tactile I2C |
| Vision | Arducam UC-261 Rev.C+ | CSI, OV5647/compatible |
| Energie | Waveshare Li-polymer Battery HAT | GPIO 40 broches, SW6106 |
| Commande | Encodeur rotatif avec poussoir | GPIO17, GPIO27, GPIO22 |
| Saisie | M5Stack CardKB | I2C-1, adresse 0x5f |

## Batterie : regle non negociable

Le Li-polymer Battery HAT est un chargeur/convertisseur **1S** : sa batterie
doit rester entre 2,8 V et 4,5 V. Il est prevu pour une Li-Po protegee de 3,7 V
nominal, 4,2 V completement chargee.

**Ne jamais mettre les trois Li-Po en serie.** Trois cellules Li-Po 1S en serie
montent a 12,6 V : cela detruirait probablement le HAT et constitue un danger.

Un montage 1S3P (parallele) reste electriquement a 3,7 V et augmente la
capacite, mais il doit respecter toutes ces conditions :

- trois cellules du meme modele, meme capacite, meme age et en bon etat ;
- tension mesuree tres proche avant tout raccordement (ne jamais assembler des
  batteries a des etats de charge differents) ;
- protection BMS 1S adaptee et fusible par branche ;
- cablage court, section suffisante, polarite validee au multimetre ;
- aucune cellule gonflee, percee ou sans protection.

Le choix le plus sur pour la premiere version est **une seule Li-Po 1S protegee
certifiee**, connectee au PH 2.0 du HAT. Pour trois batteries, utiliser ou faire
realiser un vrai pack 1S3P protege ; ne pas les ponter directement sur le
connecteur du HAT.

## Tests avant montage final

1. Pi sur alimentation secteur : ecran, tactile et camera.
2. Pi avec une seule batterie : verifier chute de tension et temperature.
3. Encodeur et CardKB, sans batterie exposee.
4. Test d'autonomie et arret propre sur batterie faible.
