# Image de diffusion — procedure de gravure

Le format de diffusion est `azoth-pi-photo-bookworm-arm64.img.xz`. Raspberry
Pi Imager sait ouvrir ce format compresse directement : il ne faut pas le
decompresser et ce n'est pas un ISO.

## Avant ecriture

1. Utiliser une microSD de 16 Go minimum, de marque fiable.
2. Telecharger l'image et verifier son checksum SHA-256 quand il est fourni.
3. Inserer la carte dans le lecteur puis ouvrir Raspberry Pi Imager.
4. `Choose OS` > `Use custom` > selectionner le fichier `.img.xz`.
5. Ouvrir les reglages avant `Write` : hote `azoth-pi-photo`, utilisateur `pi`,
   Wi-Fi, fuseau Europe/Paris et SSH par cle publique.
6. Ecrire, attendre la verification automatique, puis retirer proprement.

## Premier demarrage

- Brancher les nappes CSI et DSI avant l'alimentation.
- Premier essai sur alimentation secteur, sans manipuler les batteries.
- Attendre l'extension initiale du systeme de fichiers.
- L'ecran doit montrer l'interface Azoth Pi Photo ; sinon utiliser SSH puis
  `azoth-status`.

## Controle qualite avant diffusion

- ecran DSI et tactile presents ;
- `rpicam-hello --list-cameras` trouve l'Arducam ;
- CardKB visible a l'adresse I2C `0x5f` ;
- encodeur : gauche, droite, appui et appui long ;
- capture, redemarrage et persistence des photos ;
- test sur secteur puis autonomie sur une Li-Po 1S protegee.
