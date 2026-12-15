Liblouis est une librairie installable par la commande :
pi@raspberrypi:~/osiris $ sudo apt install liblouis-bin

Mais pour controler la version que nous utiliserons une insallation manuelle à partir des sources.

Fichier script d'installation:
wget https://github.com/liblouis/liblouis/releases/download/v3.13.0/liblouis-3.13.0.tar.gz
tar zxf liblouis-3.13.0.tar.gz
cd liblouis-3.13.0
sudo ./configure
sudo make
sudo make install

par compilation
Les tables se trouvent dans /usr/share/liblouis/
pi@raspberrypi:~/osiris $ sudo find / -name liblouis
/usr/share/liblouis
pi@raspberrypi:~/osiris $ sudo find / -name tables
/usr/share/liblouis/tables
pi@raspberrypi:~/osiris $ sudo find / -name liblouis.*
/usr/lib/arm-linux-gnueabihf/liblouis.so.17.0.0
/usr/lib/arm-linux-gnueabihf/liblouis.so.17
pi@raspberrypi:~/osiris $ lou_translate -v
lou_translate (Liblouis) 3.13.0
Copyright (C) 2019 ViewPlus Technologies, Inc. and JJB Software, Inc.
License GPLv3+: GNU GPL version 3 or later <https://gnu.org/licenses/gpl.html>.
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.


Après l'exécution de ce script la librairie n'est pas trouvée par 
$lou_translate -
par exemple...
(https://stackoverflow.com/questions/17889799/libraries-in-usr-local-lib-not-found) Pour résoudre ce problème il faut dire au loader de librairie de charger ce qui ce trouve dans usr/local/lib. C'est là que se trouve liblouis.so.20
créer un nouveau fichier dans /etc/ld.so.conf.d/ par exemple 99local.conf (99 assure que le fichier est le dernier chargé)
mettre dedans "/usr/local/lib"
lancer
$sudo ldconfig
pour prendre en compte les changements.

Copier le dossier 'louis' situé dans le dossier python de la liblouis sur le dossier racine de l'appli et "import louis" se trouve résolu.

Les tables de liblouis installée dans /usr/local/share/liblouis/tables/ sont trouvées sans qu'il soit nécessaire de modifier la config.


Remarque : Il est noté dans la doc du module python qu'il suffit de faire "sudo python setup.py install" pour installer le module python.  Cela ne fonctionne pas dans notre cas.
Incertitude sur l'install de la bibliothèque python ?
pi@raspberrypi:~/liblouis-3.13.0/python $ sudo python setup.py install
running install
running build
running build_py
creating build
creating build/lib.linux-armv7l-2.7
creating build/lib.linux-armv7l-2.7/louis
copying louis/__init__.py -> build/lib.linux-armv7l-2.7/louis
running install_lib
creating /usr/local/lib/python2.7/dist-packages/louis
copying build/lib.linux-armv7l-2.7/louis/__init__.py -> /usr/local/lib/python2.7/dist-packages/louis
byte-compiling /usr/local/lib/python2.7/dist-packages/louis/__init__.py to __init__.pyc
running install_egg_info
Writing /usr/local/lib/python2.7/dist-packages/louis-3.13.0.egg-info

L'install se fait manisfestement en python2.7 au lieu de  3.8 ?