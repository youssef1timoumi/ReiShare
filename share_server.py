import http.server
import socketserver
import os
import socket
import threading
import time

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SHARE_DIRECTORY, **kwargs)
    
    def log_message(self, format, *args):
        client_ip = self.client_address[0]
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] {client_ip} - {format % args}")

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def get_folder_size(folder_path):
    total_size = 0
    file_count = 0
    for dirpath, dirnames, filenames in os.walk(folder_path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            if os.path.exists(filepath):
                total_size += os.path.getsize(filepath)
                file_count += 1
    return total_size, file_count

# Configuration
SHARE_DIRECTORY = input("Enter folder path to share: ").strip()
PORT = int(input("Enter port (default 8000): ") or "8000")

if not os.path.exists(SHARE_DIRECTORY):
    print(f"Error: Directory '{SHARE_DIRECTORY}' does not exist!")
    exit(1)

# Get folder info
folder_size, file_count = get_folder_size(SHARE_DIRECTORY)
local_ip = get_local_ip()

print(f"\n🚀 File Server Starting...")
print(f"📁 Sharing: {SHARE_DIRECTORY}")
print(f"📊 Files: {file_count} files ({folder_size/1024/1024/1024:.1f} GB)")
print(f"🌐 Local URL: http://{local_ip}:{PORT}/")
print(f"🔗 Share this URL with others on your network")
print(f"⏹️  Press Ctrl+C to stop\n")

try:
    with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\n🛑 Server stopped")
except Exception as e:
    print(f"❌ Error: {e}")