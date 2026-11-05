# Azoth Pi Photo — vision produit

Azoth Pi Photo est un appareil photo numérique expérimental, autonome et
portable. Il doit démarrer comme un appareil fini : allumage, aperçu caméra,
choix d'un effet, déclenchement et sauvegarde sur microSD — sans clavier ni
écran externe nécessaires.

## Expérience

- Démarrage direct sur un aperçu plein écran 480 x 800.
- Effets glitch immédiats, lisibles et contrôlables en temps réel.
- Une photo enregistrée localement à chaque déclenchement.
- Commandes redondantes : tactile, encodeur rotatif et CardKB.
- Maintenance possible par SSH, jamais nécessaire pour prendre une photo.

## Jalons

1. Démarrage fiable : écran DSI, caméra CSI, stockage et alimentation.
2. Interface : aperçu, capture, cinq effets et retour visuel de sauvegarde.
3. Commandes physiques : encodeur-poussoir puis CardKB.
4. Robustesse : démarrage automatique, journaux, diagnostic et mise à jour SSH.
5. Image `.img.xz` gravable avec Raspberry Pi Imager.

## Definition de pret

Une version est prete quand une microSD gravee demarre sur l'appareil photo,
que l'ecran affiche la camera, que l'encodeur declenche une photo, et que
`azoth-status` ne signale aucun peripherique essentiel absent.
