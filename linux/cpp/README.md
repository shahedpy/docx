# C++
## XTERM
```bash
sudo nano ~/.Xresources
```

`.Xresources` file contain this text
```
! Use a truetype font and size.
xterm*faceName: Monospace
xterm*faceSize: 18
xterm*Background: black
xterm*Foreground: white
```

After writting ing `Xresources` file run this command
```
xrdb -merge ~/.Xresources
```
