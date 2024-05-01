# Ubuntu

## Update and upgrade `apt` packages
```bash
sudo apt-get update &&
sudo apt-get upgrade &&
sudo apt install build-essential
```

## How to install `.deb` file
```bash
sudo dpkg -i [file_name].deb
```

## Install `git`
```bash
sudo apt install git
```

## Install pg admin
```
https://www.pgadmin.org/download/pgadmin-4-apt/
```

## install node js
```bash
sudo apt update
sudo apt install nodejs npm -y
nodejs --version
```

## npm directory
```bash
npm root
```

## Fix Broken
```
sudo apt --fix-broken install
```

## See installed python in ubuntu
```bash
compgen -c python
```

## Remove python from ubuntu
```bash
sudo apt-get remove python3
sudo apt-get purge python3
sudo apt-get autoremove
sudo add-apt-repository --remove ppa:deadsnakes/ppa
sudo apt update
```
## Install venv
```
apt install python3.12-venv
```
