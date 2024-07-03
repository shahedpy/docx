```
sudo useradd tpluser
```
```
sudo passwd tpluser
```
```
sudo usermod -aG wheel tpluser
```
```
sudo EDITOR=nano visudo
```
Add this at the end
```
tpluser ALL=(ALL) NOPASSWD: ALL
```
