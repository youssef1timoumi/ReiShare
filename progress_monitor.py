import requests
from bs4 import BeautifulSoup
import os
import time
import sys
from urllib.parse import urljoin

def get_server_file_list(url):
    """Get list of all files from server"""
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.content, 'html.parser')
        files = []
        
        for link in soup.find_all('a'):
            href = link.get('href')
            if href and not href.startswith('..') and not href.endswith('/'):
                files.append(href)
        return files
    except:
        return []

def get_local_files(directory):
    """Get list of downloaded files"""
    if not os.path.exists(directory):
        return []
    
    files = []
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            rel_path = os.path.relpath(os.path.join(root, filename), directory)
            files.append(rel_path.replace('\\', '/'))
    return files

def get_folder_size(directory):
    """Calculate total size of downloaded files"""
    if not os.path.exists(directory):
        return 0
    
    total_size = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            if os.path.exists(filepath):
                total_size += os.path.getsize(filepath)
    return total_size

def monitor_progress(server_url, local_dir):
    print("🔍 Analyzing download progress...\n")
    
    # Get server files
    print("📡 Fetching server file list...")
    server_files = get_server_file_list(server_url)
    if not server_files:
        print("❌ Could not connect to server or no files found")
        return
    
    # Get local files
    print("📁 Scanning local files...")
    local_files = get_local_files(local_dir)
    local_size = get_folder_size(local_dir)
    
    # Calculate progress
    total_files = len(server_files)
    downloaded_files = len(local_files)
    missing_files = [f for f in server_files if f not in local_files]
    
    progress_percent = (downloaded_files / total_files * 100) if total_files > 0 else 0
    
    # Display results
    print(f"\n📊 DOWNLOAD PROGRESS")
    print(f"{'='*50}")
    print(f"📈 Progress: {progress_percent:.1f}% ({downloaded_files}/{total_files} files)")
    print(f"💾 Downloaded: {local_size/1024/1024/1024:.2f} GB")
    print(f"📋 Missing files: {len(missing_files)}")
    
    if missing_files:
        print(f"\n🔍 Next files to download:")
        for i, file in enumerate(missing_files[:10]):
            print(f"   {i+1}. {file}")
        if len(missing_files) > 10:
            print(f"   ... and {len(missing_files)-10} more files")
    
    print(f"\n{'='*50}")
    
    if progress_percent >= 100:
        print("🎉 Download complete!")
    else:
        print(f"⏳ {len(missing_files)} files remaining")

if __name__ == "__main__":
    server_url = input("Enter server URL (e.g., http://192.168.1.100:8000/): ").strip()
    local_dir = input("Enter local download directory (default: downloaded_folder): ").strip() or "downloaded_folder"
    
    if not server_url.endswith('/'):
        server_url += '/'
    
    try:
        while True:
            monitor_progress(server_url, local_dir)
            
            choice = input("\n🔄 Press Enter to refresh, 'q' to quit: ").strip().lower()
            if choice == 'q':
                break
            
            print("\n" + "="*60 + "\n")
            
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")