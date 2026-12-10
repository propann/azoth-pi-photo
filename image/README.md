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

La construction reproductible est dans `build-bookworm-image.sh`. Elle utilise
la branche officielle `bookworm-arm64` de pi-gen avec uniquement
`stage0 stage1 stage-azoth` : aucun environnement de bureau (stage2 est
ignoré), l'application tournant en plein écran KMS/DRM sans serveur X. Le
stage `stage-azoth` installe les paquets strictement nécessaires, désactive
les services inutiles (Bluetooth, swap, timers apt), vide les caches et
configure un journal volatile : l'image résultante est la plus légère
possible et n'écrit presque rien sur la microSD en fonctionnement.

Le script produit `azoth-pi-photo-bookworm-arm64.img.xz` (compression xz -9)
dans `image/output/`.

Sur Ubuntu/WSL2, copier le projet dans le disque Linux puis lancer :

```bash
./image/build-bookworm-image.sh
```

Ensuite, dans **Raspberry Pi Imager**, choisir `Use custom` et le fichier
`.img.xz` produit. Avant le flashage, ouvrir les reglages (roue dentee) et
definir : utilisateur `pi`, Wi-Fi, fuseau `Europe/Paris` et SSH par cle
publique. Ces informations sont injectees par Imager au moment du flashage,
jamais enregistrees dans Git ni dans l'image de diffusion.

## Verification du premier demarrage

L'overlay suivant est deja dans l'image :

```ini
dtoverlay=vc4-kms-v3d
dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inch
```

Avec l'ecran DSI branche avant la mise sous tension, attendre le premier
demarrage puis executer `azoth-status`. Le bloc `Display` doit indiquer un
connecteur DRM `connected`; ensuite lancer `rpicam-hello -t 0` pour verifier
le flux camera sur le 4 pouces.
