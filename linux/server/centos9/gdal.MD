# Install GDAL
```bash
sudo dnf -y install proj-devel
```
https://gdal.org/download.html

```bash
wget https://github.com/OSGeo/gdal/releases/download/v3.4.3/gdal-3.4.3.tar.gz
```
```bash
tar -xzf gdal-3.4.3.tar.gz
```
```bash
cd gdal-3.4.3
```
```bash
./configure
```
```bash
make
```
```bash
sudo make install
```
```bash
gdalinfo --version
```
