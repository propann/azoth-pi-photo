# Image flashable Azoth Pi Photo

La première image de production doit être basée sur **Raspberry Pi OS Lite
64-bit Bookworm**. Bookworm est la version explicitement documentée par
Waveshare pour l'overlay du 4inch DSI LCD.

## Méthode de développement : une carte test

1. Avec Raspberry Pi Imager, choisir `Raspberry Pi OS (Legacy) Lite (64-bit)`.
2. Dans les réglages de l'Imager, définir l'utilisateur `pi`, le Wi-Fi et SSH.
3. Flasher la carte, démarrer une première fois, puis lancer le script
   d'installation du dépôt.
4. Tester : écran, tactile, `rpicam-hello --list-cameras`, encodeur et CardKB.
5. Une fois validée, utiliser `image/make-release-image.sh` depuis un PC Linux
   ou WSL2 pour produire une image redistribuable.

## Image de diffusion

`make-release-image.sh` encapsule une image de référence et applique le
provisionnement Azoth à son premier démarrage. Le résultat est une image
flashable avec Raspberry Pi Imager ou Balena Etcher ; son premier démarrage
effectue l'installation puis lance la caméra au redémarrage suivant.

La construction finale demande l'URL exacte de l'archive Bookworm Lite fournie
par Raspberry Pi et se fait sous Linux/WSL2. Cela évite de modifier directement
une microSD depuis Windows et garde la construction reproductible.
