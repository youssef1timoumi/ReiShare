import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin, urlparse
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

stats = {'files': 0, 'total_bytes': 0, 'start_time': time.time()}

def download_folder(url, local_dir):
    os.makedirs(local_dir, exist_ok=True)
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    
    for link in soup.find_all('a'):
        href = link.get('href')
        if href and not href.startswith('..'):
            file_url = urljoin(url, href)
            local_path = os.path.join(local_dir, href.strip('/'))
            
            if href.endswith('/'):
                download_folder(file_url, local_path)
            else:
                print(f"Downloading: {href}")
                content = requests.get(file_url).content
                with open(local_path, 'wb') as f:
                    f.write(content)
                
                stats['files'] += 1
                stats['total_bytes'] += len(content)
                elapsed = time.time() - stats['start_time']
                speed = stats['total_bytes'] / elapsed / 1024 / 1024
                print(f"Files: {stats['files']} | Size: {stats['total_bytes']/1024/1024:.1f}MB | Speed: {speed:.1f}MB/s")

# Get server configuration from .env file
server_ip = os.getenv('SERVER_IP', '192.168.0.187')
server_port = os.getenv('SERVER_PORT', '8000')
server_url = f'http://{server_ip}:{server_port}/'

print(f"ReiShare - Connecting to {server_url}")
download_folder(server_url, 'downloaded_folder')
