# Ubuntu

## Update, upgrade `apt` packages and install essential softwares
```bash
sudo apt-get upgrade -y && sudo apt-get update -y && 
sudo apt-get install -y git wget python3.12-venv nodejs npm build-essential \
codeblocks codeblocks-contrib g++ libffi-dev binutils gdal-bin \
zlib1g-dev libbz2-dev libssl-dev libncurses-dev libsqlite3-dev libreadline-dev \
tk-dev libpcap-dev liblzma-dev libexpat1-dev libffi-dev python3-dev libcairo2-dev libpango1.0-dev \
libgdk-pixbuf2.0-dev libproj-dev libzstd-dev libwebp-dev libhdf5-dev libncurses5-dev \
libgdbm-dev libnss3-dev libssl-dev libreadline-dev &&
sudo snap install postman flameshot && 
sudo snap install aws-cli --classic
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



## ZIP
```bash
sudo apt install libarchive-tools
bsdtar -acvf BKSP_media_2024_09_28.zip 2024_09_28
```
