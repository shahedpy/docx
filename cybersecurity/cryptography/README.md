# 🔐 Cryptography

> Cryptographic principles, algorithms, and implementations for secure communication and data protection

## 🎯 Overview

Cryptography is the practice and study of techniques for secure communication in the presence of adversarial behavior. This section covers fundamental cryptographic concepts, algorithms, and their practical applications.

## 🔑 Core Concepts

### Cryptographic Goals

- **Confidentiality** - Protecting information from unauthorized access
- **Integrity** - Ensuring data has not been altered
- **Authentication** - Verifying identity of communicating parties
- **Non-repudiation** - Preventing denial of actions or communications

### Key Management

- **Key Generation** - Creating cryptographic keys
- **Key Distribution** - Securely sharing keys
- **Key Storage** - Protecting stored keys
- **Key Rotation** - Regular key updates

## 🔒 Symmetric Cryptography

### Block Ciphers

- **AES** (Advanced Encryption Standard) - Current standard
- **DES/3DES** - Legacy encryption standards
- **Blowfish** - Fast block cipher
- **Twofish** - AES finalist algorithm

### Stream Ciphers

- **ChaCha20** - Modern stream cipher
- **RC4** - Legacy stream cipher (deprecated)
- **Salsa20** - High-speed stream cipher

### Modes of Operation

- **ECB** - Electronic Codebook (not recommended)
- **CBC** - Cipher Block Chaining
- **GCM** - Galois/Counter Mode (authenticated encryption)
- **CTR** - Counter Mode

## 🔓 Asymmetric Cryptography

### Public Key Algorithms

- **RSA** - Rivest-Shamir-Adleman
- **ECC** - Elliptic Curve Cryptography
- **DSA** - Digital Signature Algorithm
- **ECDSA** - Elliptic Curve DSA

### Key Exchange Protocols

- **Diffie-Hellman** - Key exchange protocol
- **ECDH** - Elliptic Curve Diffie-Hellman
- **RSA Key Exchange** - Public key encryption

## 🔍 Hash Functions

### Cryptographic Hash Functions

- **SHA-256/SHA-3** - Secure Hash Algorithms
- **MD5** - Message Digest (deprecated for security)
- **BLAKE2** - High-speed hash function
- **bcrypt/scrypt/Argon2** - Password hashing

### Message Authentication

- **HMAC** - Hash-based Message Authentication Code
- **CMAC** - Cipher-based Message Authentication Code
- **Poly1305** - One-time authenticator

## 📜 Digital Signatures

### Signature Algorithms

- **RSA Signatures** - RSA-based digital signatures
- **ECDSA** - Elliptic Curve Digital Signature Algorithm
- **EdDSA** - Edwards-curve Digital Signature Algorithm

### Certificate Authorities

- **X.509 Certificates** - Digital certificate standard
- **PKI** - Public Key Infrastructure
- **Certificate Chains** - Trust hierarchies
- **OCSP** - Online Certificate Status Protocol

## 🌐 Cryptographic Protocols

### Secure Communication

- **TLS/SSL** - Transport Layer Security
- **IPSec** - Internet Protocol Security
- **SSH** - Secure Shell
- **Signal Protocol** - End-to-end encryption

### Authentication Protocols

- **Kerberos** - Network authentication protocol
- **SAML** - Security Assertion Markup Language
- **OAuth 2.0** - Authorization framework
- **OpenID Connect** - Identity layer on OAuth 2.0

## 🛠️ Cryptographic Libraries

### Popular Libraries

- **OpenSSL** - General-purpose cryptography library
- **libsodium** - Modern, easy-to-use crypto library
- **Bouncy Castle** - Java/C# cryptography APIs
- **PyCryptodome** - Python cryptographic library

### Language-Specific

- **Node.js Crypto** - Built-in Node.js crypto module
- **Python Cryptography** - Modern Python crypto library
- **Java Security** - Built-in Java security APIs
- **Go Crypto** - Go standard crypto packages

## ⚠️ Common Vulnerabilities

### Implementation Flaws

- **Side-channel attacks** - Timing, power analysis
- **Padding oracle attacks** - CBC mode vulnerabilities
- **Weak random number generation** - Predictable keys
- **Protocol downgrade attacks** - Forcing weak algorithms

### Best Practices

- Use established, peer-reviewed algorithms
- Implement proper key management
- Validate all cryptographic implementations
- Keep cryptographic libraries updated

## 🔬 Cryptanalysis

### Attack Methods

- **Brute Force** - Exhaustive key search
- **Dictionary Attacks** - Common password testing
- **Rainbow Tables** - Pre-computed hash lookups
- **Differential Cryptanalysis** - Statistical analysis

### Quantum Threats

- **Shor's Algorithm** - Breaks RSA and ECC
- **Grover's Algorithm** - Weakens symmetric crypto
- **Post-Quantum Cryptography** - Quantum-resistant algorithms

## 🔗 Related Topics

- **[Password Cracking](../password-cracking/)** - Password security and hashing
- **[Network Security](../network-security/)** - Network encryption protocols
- **[Penetration Testing](../penetration-testing/)** - Cryptographic security assessment

## 📚 Learning Resources

### Books

- "Applied Cryptography" by Bruce Schneier
- "Cryptography Engineering" by Ferguson, Schneier, and Kohno
- "Serious Cryptography" by Jean-Philippe Aumasson

### Online Courses

- **Coursera Cryptography** - Stanford University
- **edX Applied Cryptography** - Various institutions
- **Cybrary Cryptography** - Free cybersecurity training

---

> **Note**: Always use established cryptographic libraries and avoid implementing cryptographic algorithms from scratch unless you are a cryptography expert.