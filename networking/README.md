# 🌐 Networking & Protocols

> Network protocols, web technologies, and communication standards

## 📁 Directory Structure

### 🔗 Protocols

- **[HTTP](protocols/http.md)** - Hypertext Transfer Protocol fundamentals

### 🌐 Web Technologies

- **[JSON](web-technologies/json/)** - JavaScript Object Notation handling

## 🎯 Learning Path

1. **Network Fundamentals**: Start with basic concepts
2. **Protocol Deep Dives**: HTTP, TCP/IP, DNS
3. **Web Technologies**: JSON, REST APIs, WebSockets
4. **Security**: SSL/TLS, authentication, encryption

## 🔗 Related Sections

- **[Backend APIs](../backend/api/)** - API development and consumption
- **[DevOps Networking](../devops/infrastructure/networking/)** - Infrastructure networking
- **[Systems](../systems/)** - System administration and Linux networking

## 📚 Key Concepts

### Network Ports

In computer networking, a port is a communication endpoint that allows different processes or services to connect and
communicate with each other over a network. Ports are essential for enabling communication between devices,
applications, and services within a networked environment.

Here are some key points about networking ports:

1. **Port Number**: Ports are identified by numbers ranging from 0 to 65535. Ports from 0 to 1023 are known as
   well-known ports or system ports, and they are typically reserved for specific services and protocols. Ports from
   1024 to 49151 are registered ports, which can be used by user applications upon registration with the Internet
   Assigned Numbers Authority (IANA). Ports from 49152 to 65535 are dynamic or private ports, which can be used by
   client applications for temporary connections.

2. **TCP and UDP**: Ports are associated with either the TCP (Transmission Control Protocol) or UDP (User Datagram
   Protocol). TCP provides reliable, connection-oriented communication between devices, while UDP provides
   connectionless communication, which is faster but less reliable than TCP. Each protocol has its own set of port
   numbers, although some ports may be used by both TCP and UDP.

3. **Well-known Ports**: Well-known ports are reserved for specific services and protocols. For example, port 80 is
   reserved for HTTP (Hypertext Transfer Protocol), which is used for serving web pages, while port 443 is reserved
   for HTTPS (HTTP Secure), which encrypts HTTP traffic using SSL/TLS.

4. **Service Identification**: Ports help identify the type of service or protocol being used. For instance, when a
   client connects to a server on port 25, it expects to communicate with a mail server using the SMTP (Simple Mail
   Transfer Protocol). Similarly, port 22 is commonly associated with SSH (Secure Shell) for secure remote access,
   and port 21 is used for FTP (File Transfer Protocol).

5. **Firewall and Security**: Ports play a crucial role in network security. Firewalls use port numbers to control the
   flow of network traffic, allowing or blocking specific ports based on predefined rules. Administrators can
   configure firewalls to restrict access to certain ports to enhance network security and protect against
   unauthorized access or malicious activity.

In summary, networking ports facilitate communication between devices, applications, and services by providing
standardized endpoints for data transmission. They play a vital role in enabling the exchange of information across
networks while also serving as a fundamental aspect of network security and management.

## Port Reference

Here are some commonly used and well-known ports that are frequently encountered:

1. **HTTP (Hypertext Transfer Protocol):**

    - Port: 80
    - Description: Used for unencrypted web browsing.

1. **HTTPS (HTTP Secure):**

    - Port: 443
    - Description: Used for secure web browsing.

1. **FTP (File Transfer Protocol):**

    - Port: 21
    - Description: Used for transferring files between a client and server on a network.

1. **SSH (Secure Shell):**

    - Port: 22
    - Description: Provides secure, encrypted access to a remote machine for command-line interaction.

1. **SMTP (Simple Mail Transfer Protocol):**

    - Port: 25
    - Description: Used for sending email messages between servers.

1. **POP3 (Post Office Protocol version 3):**

    - Port: 110
    - Description: Used for retrieving email from a remote server.

1. **IMAP (Internet Message Access Protocol):**

    - Port: 143
    - Description: Used for accessing email on a remote mail server.

1. **DNS (Domain Name System):**

    - Port: 53
    - Description: Used for translating domain names to IP addresses.

1. **RDP (Remote Desktop Protocol):**

    - Port: 3389
    - Description: Allows remote access to Windows-based systems.

1. **SFTP (SSH File Transfer Protocol):**

    - Port: 22 (or sometimes other custom ports)
    - Description: Provides secure file transfer and manipulation over a secure SSH channel.

1. **MySQL Database Server:**

    - Port: 3306
    - Description: Used for accessing MySQL databases.

1. **PostgreSQL Database Server:**

    - Port: 5432
    - Description: Used for accessing PostgreSQL databases.

These ports represent a subset of commonly used ports across various networking applications and services.
