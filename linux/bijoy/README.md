Install Bijoy in Linux
-----------------------
```bash
sudo apt-get install ibus-m17n
sudo chmod 777 /usr/share/m17n/
sudo chmod 777 /usr/share/m17n/icons/
```

## Copy the `.mim` files and paste here
```bash
nautilus /usr/share/m17n/
```

## Copy the `.png` files and paste here
```bash
nautilus /usr/share/m17n/icons/
```

```bash
sudo chmod 777 /var/lib/dpkg/info/m17n-db.list
```
```bash
nano /var/lib/dpkg/info/m17n-db.list
```
```
/usr/share/m17n/icons/bn-bijoyClassic.png
/usr/share/m17n/bn-bijoyClassic.mim
/usr/share/m17n/icons/bn-bijoyUnicode.png
/usr/share/m17n/bn-bijoyUnicode.mim
```
