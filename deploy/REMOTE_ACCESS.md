# Acces SSH et maintenance

L'image conserve SSH pour maintenir la machine. Garde le port 22 sur ton
reseau local ou derriere un VPN que tu controles.

## Premiere connexion

Dans Raspberry Pi Imager, definir avant le flashage l'hote `azoth-pi-photo`,
l'utilisateur `pi`, le Wi-Fi, SSH et une cle publique. Puis connecter :

```bash
ssh pi@azoth-pi-photo.local
```

Si `.local` ne se resout pas sous Windows, utiliser l'adresse IP affichee sur
l'ecran ou celle attribuee par la box.

## Securiser par cle

Apres avoir teste une connexion par cle dans une seconde fenetre SSH :

```bash
printf 'PasswordAuthentication no\nPermitRootLogin no\n' | sudo tee /etc/ssh/sshd_config.d/azoth.conf
sudo systemctl restart ssh
```

## Commandes de maintenance

- `azoth-status` affiche le service, les cameras, le bus I2C et les journaux.
- `azoth-update` recupere le depot, reinstalle les fichiers puis relance l'app.
- `journalctl -u azoth-pi-photo -f` affiche les journaux en direct.

Le code actif est dans `/opt/azoth-pi-photo`. Les photos sont separees dans
`/home/pi/Pictures/AzothPiPhoto`.
