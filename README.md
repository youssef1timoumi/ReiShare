# 📁 Local Network File Sharing & Download Tools

A collection of Python scripts for sharing and downloading files over local networks with resume capability and progress monitoring.

## 🚀 Features

- **Fast Local Network Sharing** - Share folders via HTTP server
- **Resume Downloads** - Continue interrupted downloads without re-downloading
- **Progress Monitoring** - Real-time download progress and statistics  
- **Cross-Platform** - Works on Windows, macOS, and Linux
- **No Dependencies** - Uses only Python standard library (except BeautifulSoup)

## 📋 Requirements

```bash
pip install requests beautifulsoup4
```

## 🛠️ Scripts Overview

### 1. `share_server.py` - File Sharing Server
**For the person sharing files**

```bash
python share_server.py
```

- Creates HTTP server to share any folder
- Shows folder size and file count
- Displays your local IP for others to connect
- Logs all download activity with timestamps

### 2. `app.py` - Basic Downloader  
**For downloading files (original version)**

```bash
python app.py
```

- Downloads entire folder structure from HTTP server
- Shows real-time speed and progress
- Simple and straightforward

### 3. `resume_download.py` - Smart Resume Downloader
**For resuming interrupted downloads**

```bash
python resume_download.py
```

- Skips already downloaded files
- Handles corrupted/partial files
- Perfect for continuing after network issues
- Shows skipped vs downloaded file counts

### 4. `progress_monitor.py` - Download Progress Tracker
**For monitoring download progress**

```bash
python progress_monitor.py
```

- Shows download percentage completion
- Lists missing files
- Displays total downloaded size
- Real-time progress updates

## 📖 Usage Guide

### Sharing Files (Server Side)

1. Run the sharing server:
   ```bash
   python share_server.py
   ```

2. Enter the folder path you want to share
3. Choose a port (default: 8000)
4. Share the displayed URL with others

**Example:**
```
Enter folder path to share: C:\Games\MyGame
Enter port (default 8000): 8000

🚀 File Server Starting...
📁 Sharing: C:\Games\MyGame  
📊 Files: 1500 files (101.2 GB)
🌐 Local URL: http://192.168.1.100:8000/
🔗 Share this URL with others on your network
```

### Downloading Files (Client Side)

#### First Time Download
```bash
python app.py
```
Edit the script to change the server URL and download folder.

#### Resume Interrupted Download
```bash
python resume_download.py
```
Automatically skips existing files and continues where you left off.

#### Monitor Progress
```bash
python progress_monitor.py
```
Enter server URL and local folder to see detailed progress.

## 🔧 Configuration

### Changing Server URL
Edit the URL in the download scripts:
```python
download_folder('http://YOUR-FRIEND-IP:8000/', 'downloaded_folder')
```

### Custom Download Folder
Change the destination folder:
```python
download_folder('http://192.168.1.100:8000/', 'my_custom_folder')
```

## 🚨 Troubleshooting

### Connection Issues
- Ensure both devices are on the same network
- Check firewall settings
- Verify the server is running and accessible

### Resume Not Working
- Make sure you're using the same download folder
- Check if the server URL is still accessible
- Corrupted files will be automatically re-downloaded

### Slow Downloads
- Use wired connection instead of WiFi
- Close other network-intensive applications
- Check if antivirus is scanning downloaded files

## 💡 Tips

- **Large Files**: The resume feature is perfect for large game folders or media collections
- **Network Stability**: If downloads keep failing, try downloading smaller batches
- **Progress Tracking**: Use the progress monitor in a separate terminal while downloading
- **Multiple Downloads**: You can run multiple download scripts to different folders

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the MIT License.

---

**Made for easy local network file sharing between friends! 🎮📁**