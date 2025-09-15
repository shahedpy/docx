# 🌐 Development Web Server

> Simple HTTP server for local development and documentation serving

## 📖 Overview

A lightweight web server solution for serving static files during development. Perfect for testing HTML documentation, static websites, or any file-based projects that need to be served over HTTP.

## 🚀 Quick Start

### Basic Usage

```bash
# Start server on default port 8000
python -m http.server 8000
```

### Access Your Files

Once the server is running, open your browser and navigate to:
```
http://localhost:8000
```

## ⚙️ Configuration Options

### Custom Port

```bash
# Start server on custom port
python -m http.server 3000
python -m http.server 9000
```

### Specific Directory

```bash
# Serve files from a specific directory
cd /path/to/your/project
python -m http.server 8000

# Or specify directory
python -m http.server 8000 --directory /path/to/serve
```

### Bind to Specific Address

```bash
# Bind to specific IP address
python -m http.server 8000 --bind 127.0.0.1

# Make accessible from other devices on network
python -m http.server 8000 --bind 0.0.0.0
```

## 📝 Common Use Cases

### 1. Documentation Serving

Perfect for serving markdown documentation that's been converted to HTML or static site generators.

```bash
# Navigate to your docs folder
cd docs/
python -m http.server 8000
```

### 2. Frontend Development

Serve static HTML, CSS, and JavaScript files during development.

```bash
# Navigate to your frontend project
cd frontend/
python -m http.server 3000
```

### 3. File Sharing

Quick way to share files over the local network.

```bash
# Make files accessible to other devices
python -m http.server 8000 --bind 0.0.0.0
```

## 🔧 Advanced Features

### HTTPS Support

For HTTPS, you can use the `ssl` module:

```bash
# Create a simple HTTPS server (requires SSL certificates)
python -c "
import http.server, ssl, socketserver

PORT = 8000
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(('', PORT), Handler) as httpd:
    httpd.socket = ssl.wrap_socket(httpd.socket, certfile='./server.pem', server_side=True)
    print(f'Server running on https://localhost:{PORT}')
    httpd.serve_forever()
"
```

### Custom Headers

For more control, create a custom server script:

```python
# custom_server.py
import http.server
import socketserver
from functools import partial

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

PORT = 8000
with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
    print(f"Server running on http://localhost:{PORT}")
    httpd.serve_forever()
```

## 🛠️ Troubleshooting

### Port Already in Use

```bash
# Check what's using the port
lsof -i :8000

# Kill process using the port
kill -9 <PID>

# Or use a different port
python -m http.server 8001
```

### Permission Denied

```bash
# Use a port above 1024 for non-root users
python -m http.server 8000

# Or run with sudo for ports below 1024 (not recommended)
sudo python -m http.server 80
```

### Directory Not Found

```bash
# Check current directory
pwd

# List files to verify content
ls -la

# Navigate to correct directory
cd /path/to/your/files
```

## 🔐 Security Considerations

### Local Development Only

- By default, only accessible from localhost (`127.0.0.1`)
- Use `--bind 0.0.0.0` carefully as it exposes server to network

### File Access

- Server serves all files in the current directory and subdirectories
- Be careful not to expose sensitive files
- Consider creating a dedicated `public` or `dist` folder

### Production Warning

⚠️ **This server is for development only!** Do not use in production environments.

## 🎯 Best Practices

1. **Dedicated Directory**: Create a specific folder for files you want to serve
2. **Port Management**: Use consistent ports for different projects
3. **Documentation**: Document the port and setup in your project README
4. **Security**: Never serve sensitive files or use in production

## 🔗 Related Tools

- **[Live Server](../productivity/)** - VS Code extension for auto-reload
- **[nginx](../../devops/infrastructure/)** - Production web server
- **[Apache](../../devops/infrastructure/)** - Alternative web server

## 📚 Additional Resources

- [Python http.server Documentation](https://docs.python.org/3/library/http.server.html)
- [MDN Web Docs - HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Web Server Basics](../../networking/web-technologies/)