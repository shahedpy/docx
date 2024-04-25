To add 4GB of swap memory in CentOS, you can follow these general steps:
## 1. Check Current Swap Usage:
Before adding more swap, it's a good idea to check the current swap usage on your system. You can use the following command:
```bash
swapon --show
```
## 2. Create a Swap File:
If you don't have a swap file already, you can create one. In this example, we'll create a 4GB swap file:
```bash
sudo fallocate -l 4G /swapfile
```
or  
If the `fallocate` command is not available, you can use `dd`:
```bash
sudo dd if=/dev/zero of=/swapfile bs=1M count=4096
```
## 3. Set Permissions:
Ensure that only the root user can read and write to the swap file:
```bash
sudo chmod 600 /swapfile
```
## 4. Set Up Swap Space:
Mark the file as swap space:
```bash
sudo mkswap /swapfile
```
## 5. Enable the Swap File:
Activate the swap file:
```bash
sudo swapon /swapfile
```
To make the swap file persistent across reboots, add the following line to the `/etc/fstab` file:
```bash
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```
## 6. Adjust Swappiness (Optional):
You may want to adjust the swappiness value to control the tendency of the kernel to move processes out of physical memory and onto the swap space. Edit the `/etc/sysctl.conf` file or add a new file in the `/etc/sysctl.d/` directory:
```bash
sudo nano /etc/sysctl.conf
```
Add or modify the following line to set the swappiness value (for example, a value of 10):
```bash
vm.swappiness=10
```
Apply the changes:
```bash
sudo sysctl -p
```
## 7. Check Swap Again:
Verify that the new swap space is active and available:
```bash
swapon --show
```
This process should add 4GB of swap memory to your CentOS system. Remember to adjust commands or paths if there are changes in the CentOS version or configurations. Additionally, always ensure you have a backup before making significant changes to your system.


------------------------------------------------------------------------------------------------------------


### Check Current Swap Size:
```bash
swapon -s
```

### Turn off swap memory:
```bash
sudo swapoff /swapfile
```

### Remove swap file:
```bash
sudo rm /swapfile
```
