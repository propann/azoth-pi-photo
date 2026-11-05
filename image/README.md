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
la branche officielle `bookworm-arm64` de pi-gen, installe l'application et
produit `azoth-pi-photo-bookworm-arm64.img.xz` dans `image/output/`.

Sur Ubuntu/WSL2, copier le projet dans le disque Linux puis lancer :

```bash
export AZOTH_PI_PASSWORD='un-mot-de-passe-unique'
export AZOTH_PI_SSH_PUBLIC_KEY="$(cat ~/.ssh/id_ed25519.pub)"
./image/build-bookworm-image.sh
```

Le mot de passe et la cle publique ne sont jamais ecrits dans ce depot. La cle
est obligatoire : SSH est livre en mode cle publique uniquement.
