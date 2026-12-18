# Niveau de batterie en Bluetooth Low Energy

## Pourquoi

La liaison braille avec les lecteurs d'écran passe par le Bluetooth classique (RFCOMM) et le protocole Esys.
macOS et iOS ne lisent jamais le contenu de cette liaison : ils n'affichent la batterie d'un appareil
Bluetooth que s'il utilise un mécanisme standard.

Le bnote publie donc, à côté de la liaison braille, le **service Batterie standard du Bluetooth Low Energy**
(service GATT `0x180F`, caractéristique « Battery Level » `0x2A19`), déclaré auprès de BlueZ par D-Bus.

## Fonctionnement

- `bnote/bt/ble_battery.py` — `BleBatteryService` : application GATT et annonce BLE connectable,
  dans leur propre fil d'exécution (boucle asyncio). Le niveau est notifié aux appareils abonnés
  à chaque changement. Ses méthodes peuvent être appelées depuis n'importe quel fil.
- `bnote/bt/ble_battery_reporter.py` — `BleBatteryReporter` : demande l'état de la batterie à la STM32
  toutes les 60 secondes (elle ne l'envoie que sur demande) et transmet le niveau au service.
  Le service n'est démarré qu'après la première réponse de la STM32, pour ne jamais annoncer
  un niveau faux.
- `bnote/bnote_start.py` : crée le `BleBatteryReporter` à l'initialisation du Bluetooth, l'appelle dans
  la boucle principale et l'arrête avec le bnote.

Si BlueZ refuse le service (pas de BLE, droits insuffisants…), l'erreur est écrite dans le journal et le
bnote continue de fonctionner normalement.

## Tester

### 1. Le service seul, sans l'application bnote

Sur le bnote, application arrêtée, dans l'environnement Python du bnote :

```
python3 -m bnote.bt.ble_battery --level 42
python3 -m bnote.bt.ble_battery --cycle      # le niveau baisse de 10 % toutes les 10 secondes
```

Le message « Service Batterie BLE actif » confirme que BlueZ a accepté le service et l'annonce.

Erreurs possibles :

- `AccessDenied` : l'utilisateur qui lance bnote doit avoir le droit de parler à BlueZ
  (`sudo usermod -aG bluetooth pi`, puis redémarrer) ;
- `NotSupported` / `Failed` sur l'annonce : vérifier que le contrôleur gère le BLE
  (`btmgmt info` doit montrer `le` dans « current settings ») et que `ControllerMode` n'est pas `bredr`
  dans `/etc/bluetooth/main.conf`.

### 2. Vérifier le service avec une application de diagnostic

Avec une application comme nRF Connect ou LightBlue :

1. rechercher les appareils : le bnote doit apparaître sous son nom Bluetooth ;
2. s'y connecter : le service « Battery » (`180F`) doit apparaître ;
3. lire « Battery Level » : la valeur doit correspondre au niveau publié ; activer les notifications et
   vérifier que la valeur suit le mode `--cycle`.

### 3. Vérifier l'affichage du système

- **Mac** : le niveau apparaît dans le menu Bluetooth (ou Réglages Système > Bluetooth) une fois
  le bnote connecté ;
- **iPhone** : widget Batteries.

La liaison braille (RFCOMM) doit continuer à fonctionner normalement pendant que le service BLE est actif.

## Pistes

- ajouter un réglage pour activer ou désactiver le service ;
- nouvel essai automatique si BlueZ refuse le service au démarrage.
