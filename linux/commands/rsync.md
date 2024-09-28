# rsync

To copy a Linux server's entire directory to a local machine, we can use the `rsync` command. `rsync` is a powerful tool for efficiently transferring and synchronizing files between two locations.

```bash
rsync -avz --update --progress username@remote_server_ip:/path/to/source/media/ /path/to/destination/media/
```
```bash
rsync -avz --ignore-existing username@remote_server_ip:/path/to/source/media/ /path/to/destination/media/
```

## Explanation of the options used:
- `-a`: Archive mode, which preserves permissions, ownership, timestamps, and recursive copying.  
- `-v`: Verbose mode, shows the files being copied.  
- `-z`: Compresses the data during transfer, reducing the amount of data sent over the network.  
`--update`

## Replace the following placeholders in the command:
**username:** Your username on the remote server.  
**remote_server_ip:** The IP address or hostname of the remote server.  
**/path/to/source/directory:** The path of the directory on the remote server that you want to copy.  
**/path/to/destination/local/directory:** The path on your local machine where you want to store the copied files. 
