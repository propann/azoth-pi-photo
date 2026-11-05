# Azoth Pi Photo

Appareil photo glitch autonome pour Raspberry Pi 3 Model B+.

Il transforme un Raspberry Pi en boîtier photo dédié : démarrage direct sur
l'interface tactile, aperçu CSI, effets visuels, capture sur microSD, commandes
physiques et mini-clavier M5Stack CardKB.

## Matériel cible

- Raspberry Pi 3B+ (1 Go), Raspberry Pi OS Lite 64-bit **Bookworm**.
- Waveshare 4inch DSI LCD, 480 x 800.
- Arducam UC-261 Rev.C+ CSI (OV5647 ou compatible).
- Waveshare Li-polymer Battery HAT.
- Encodeur rotatif mécanique avec poussoir.
- M5Stack CardKB/Hat CardKB (I2C, adresse `0x5f`).

La vision, les jalons et le cablage de securite sont documentes dans
[`docs/PROJECT.md`](docs/PROJECT.md) et [`docs/HARDWARE.md`](docs/HARDWARE.md).
Les sources publiques et les choix d'integration sont dans
[`docs/UPSTREAM_RESEARCH.md`](docs/UPSTREAM_RESEARCH.md).

## Contrôles

| Contrôle | Action |
| --- | --- |
| Encodeur | Naviguer dans les effets / régler l'intensité |
| Appui encodeur | Déclencher une photo |
| Appui long encodeur | Ouvrir/quitter les réglages |
| CardKB `SPACE` ou `ENTER` | Déclencher |
| CardKB `[` / `]` | Effet précédent / suivant |
| CardKB `-` / `+` | Intensité moins / plus |
| CardKB `Q` | Quitter l'application |
| Tactile | Déclencher avec le bouton à l'écran |

## Câblage provisoire de l'encodeur

| Encodeur | Raspberry Pi GPIO (BCM) | Broche physique |
| --- | ---: | ---: |
| GND / C | GND | 6 |
| CLK / A | GPIO17 | 11 |
| DT / B | GPIO27 | 13 |
| SW | GPIO22 | 15 |

Les entrées sont en pull-up interne : l'encodeur doit relier chaque signal à
GND lorsqu'il est actionné.

Le CardKB se branche sur I2C-1 : SDA GPIO2 (broche 3), SCL GPIO3 (broche 5),
3V3 et GND. **Ne jamais relier SDA/SCL à une alimentation 5 V.** Avant le
câblage définitif, vérifier si le modèle exact de CardKB possède des pull-ups
vers 3,3 V ; ajouter un convertisseur de niveau I2C bidirectionnel si ses
signaux sont tirés vers 5 V.

## Installation sur le Pi

Après avoir préparé la microSD avec Raspberry Pi OS Lite 64-bit Bookworm :

```bash
git clone https://github.com/propann/azoth-pi-photo.git
cd azoth-pi-photo
sudo ./deploy/install.sh
sudo reboot
```

Le script active I2C, configure l'écran Waveshare, installe les dépendances et
active `azoth-pi-photo.service`.

## Image microSD

Le dossier [`image/`](image/) contient le procédé reproductible pour obtenir
une image `.img.xz` flashable. Il est volontairement séparé du code de
l'application afin de pouvoir tester et mettre à jour l'app sans reflasher les
cartes.

La gravure et la recette materielle sont decrites dans
[`docs/IMAGE_RELEASE.md`](docs/IMAGE_RELEASE.md).

## Maintenance a distance

SSH et mDNS sont installes dans l'image. Raspberry Pi Imager definit au
flashage le Wi-Fi, l'utilisateur et la cle SSH. Une fois le Pi relie au Wi-Fi :

```bash
ssh pi@azoth-pi-photo.local
azoth-status
azoth-update
```

Voir [`deploy/REMOTE_ACCESS.md`](deploy/REMOTE_ACCESS.md) pour la premiere
connexion et la securisation par cle SSH.

## Sécurité

Ne jamais couper l'alimentation pendant une écriture photo ou une mise à jour.
La première carte microSD doit être testée avec alimentation secteur avant de
passer au Battery HAT.
