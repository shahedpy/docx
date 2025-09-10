# FTP (File Transfer Protocol)
The File Transfer Protocol (FTP) is a standard communication protocol used for the transfer of computer files from a server to a client on a computer network.
FTP uses two parallel TCP connections to transfer a file
1. A **control** connecttion (Port: 21)
The control connection is used for sending control information between the two hosts—information such as user identification, password, commands to change remote directory, and commands to “put” and “get” files.
2. A **data** connection (Port: 20)
The data connection is used to actually send a file. Because FTP uses a separate control connection, FTP is said to send its control information out- of-band.
