# Ubuntu

## Update and upgrade `apt` packages
```bash
sudo apt-get upgrade &&
sudo apt-get update &&
```

## Install `git`, `venv`, `nodejs`, `npm`, `build-essential`
```bash
sudo apt install -y git python3.12-venv nodejs npm build-essential
```
```
sudo apt install codeblocks
sudo apt install codeblocks-contrib
```

## Install pg admin
```
https://www.pgadmin.org/download/pgadmin-4-apt/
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

## How to install `.deb` file
```bash
sudo dpkg -i [file_name].deb
```

## Flameshot
```
sudo snap install flameshot
```
