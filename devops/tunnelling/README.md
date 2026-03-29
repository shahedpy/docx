# Tunnelling

## Verify autossh installed

```bash
autossh -V
# or
autossh -V
```

## Install `autossh`

```bash
sudo dnf install epel-release -y && 
sudo dnf update -y && 
sudo dnf install autossh -y && 
autossh -V
```

### Manual Installation

```bash
cd /tmp/ && 
wget https://github.com/Autossh/autossh/archive/refs/heads/main.tar.gz && 
tar -xzf main.tar.gz && 
cd autossh-main/ && 
./configure && 
make && 
sudo make install && 
export PATH=$PATH:/usr/local/bin && 
autossh -V
```

