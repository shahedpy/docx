# OSI (Open System Interconnection) Model
The OSI (Open Systems Interconnection) Model is a conceptual framework that standardizes how different computer systems communicate over a network. Developed by the International Organization for Standardization (ISO), it divides network communication into seven layers, each with specific roles and responsibilities.
## The Seven Layers of the OSI Model
1. **Physical Layer:** This is the lowest layer, responsible for the physical connection between devices. It transmits raw bits over a medium (e.g., cables, fiber optics) and handles bit synchronization, transmission modes, and physical topologies. Devices like hubs, repeaters, and modems operate here.
2. **Data Link Layer:** Ensures error-free data transfer between nodes. It organizes data into frames and handles MAC (Media Access Control) and LLC (Logical Link Control). Devices like switches and bridges function at this layer.
3. **Network Layer:** Manages data routing, addressing, and packet forwarding across networks. It uses IP addresses for logical addressing and determines the best path for data transmission. Routers operate at this layer.
4. **Transport Layer:** Ensures reliable data delivery between end systems. It segments data, manages flow control, and provides error detection. Protocols like TCP (reliable) and UDP (faster but less reliable) are used here.
5. **Session Layer:** Establishes, manages, and terminates communication sessions between applications. It also provides synchronization and dialog control. Protocols like NetBIOS and PPTP operate at this layer.
6. **Presentation Layer:** Handles data translation, encryption, and compression. It ensures that data is in a readable format for the application layer. Examples include formats like JPEG, MPEG, and protocols like TLS/SSL.
7. **Application Layer:** The topmost layer, directly interacting with users. It provides network services like email (SMTP), file transfer (FTP), and web browsing (HTTP/HTTPS).
