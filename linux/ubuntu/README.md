# Ubuntu

## Update, upgrade `apt` packages and install essential softwares
```bash
sudo apt-get upgrade && sudo apt-get update && 
sudo apt-get install -y git python3.12-venv nodejs npm build-essential codeblocks codeblocks-contrib g++ libffi-dev binutils gdal-bin

```
```bash
sudo apt-get install -y zlib1g-dev libbz2-dev libssl-dev libncurses-dev libsqlite3-dev libreadline-dev \
tk-dev libpcap-dev liblzma-dev libexpat1-dev libffi-dev python3-dev libcairo2-dev libpango1.0-dev \
libgdk-pixbuf2.0-dev libproj-dev libzstd-dev libwebp-dev libhdf5-dev
```
```bash
sudo snap install postman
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

## GDAL Installation
```bash
sudo add-apt-repository ppa:ubuntugis/ppa
sudo apt-get update
sudo apt-get install gdal-bin
sudo apt-get install libgdal-dev
export CPLUS_INCLUDE_PATH=/usr/include/gdal
export C_INCLUDE_PATH=/usr/include/gdal
pip install GDAL
```

## Install `aws`
```bash
sudo snap install aws-cli --classic
aws --version
```
