# Recherche amont et integrations

Ce projet s'appuie sur des interfaces publiees, documentees et compatibles avec
Raspberry Pi OS. Aucun firmware constructeur ferme n'est copie ou modifie.

| Element | Source publique | Ce que nous utilisons | Licence / regle |
| --- | --- | --- | --- |
| Capture CSI | [rpicam-apps](https://github.com/raspberrypi/rpicam-apps) | Validation camera, outils de diagnostic et architecture libcamera | BSD-2-Clause ; ne copier que le code necessaire avec attribution |
| API Python camera | [Picamera2](https://github.com/raspberrypi/picamera2) | `capture_array`, reglages capteur, capture haute qualite | Paquet Raspberry Pi OS, API publique |
| Ecran DSI | [Wiki Waveshare 4inch DSI LCD](https://www.waveshare.com/wiki/4inch_DSI_LCD) | Overlay `vc4-kms-dsi-waveshare-panel,4_0_inch` | Configuration, pas de pilote copie |
| Capteur OV5647 | [Arducam 5MP OV5647](https://docs.arducam.com/Raspberry-Pi-Camera/Native-camera/5MP-OV5647/) | Driver natif Raspberry Pi quand le module est bien OV5647 | Ne pas installer Pivariety pour une camera native |
| CardKB | [documentation M5Stack](https://github.com/m5stack/m5-docs/blob/master/docs/en/unit/cardkb.md) | Lecture I2C a l'adresse `0x5f`, un octet par touche | Protocole documente ; implementation maison minimale |

## Decisions techniques

1. **Pile camera native.** Bookworm + Picamera2/libcamera. Les anciennes APIs
   `raspistill`, `raspivid` et Picamera originale sont exclues.
2. **Ecran par DRM/KMS.** L'overlay Waveshare est configure au boot. L'app
   tourne en plein ecran SDL/KMS, sans bureau obligatoire.
3. **Arducam.** Commencer avec `dtoverlay=ov5647` seulement si
   `rpicam-hello --list-cameras` ne detecte pas automatiquement le capteur.
   Le driver Pivariety est reserve aux capteurs Arducam non natifs et ne doit
   pas etre ajoute a un OV5647 standard.
4. **CardKB.** Le clavier fournit deja les combinaisons Shift/Sym/Fn ; notre
   logiciel interprete seulement les octets recus et traduit les commandes.
5. **Effets originaux.** Les algorithmes glitch sont implementes dans ce depot
   sur des frames RGB, sans dependance a un firmware tiers.

## Fonctions a developper

- profils de capture : instantane rapide, haute resolution, retardateur ;
- controles capteur : exposition, gain, balance des blancs, orientation ;
- effets non destructifs : RGB shift, scanlines, datamosh visuel, posterisation,
  dither et melange de trames ;
- galerie tactile et suppression protegee ;
- diagnostics de demarrage et mode maintenance SSH ;
- journal d'erreurs et reprise apres camera absente ;
- export et copie securisee des photos.

## Validation materielle obligatoire

Les sources de l'ecran confirment l'overlay DSI et les sources Raspberry Pi
confirment la pile camera ; elles ne remplacent pas une verification sur la
revision exacte de l'Arducam. Avant tout developpement de fonction avancee,
capturer la sortie de :

```bash
azoth-status
rpicam-hello --list-cameras
i2cdetect -y 1
```
