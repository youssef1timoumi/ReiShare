# ReiShare - Local Network File Downloader

Download files from local network HTTP servers with resume capability.

## How it works

**Host (sharing files):** Run `python -m http.server 8000` in the folder you want to share
**Downloader:** Configure `.env` with host's IP, then run the download scripts

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Edit `.env` with the host's IP address
3. Run `python app.py` for new downloads or `python resume_download.py` to continue interrupted downloads

## Files

**app.py** - Basic downloader for first-time downloads. Downloads everything from the server.

**resume_download.py** - Smart downloader that skips existing files. Use this to continue interrupted downloads.

**progress_monitor.py** - Shows download progress percentage and missing files. Run this to check how much is left.

**.env** - Configuration file. Update SERVER_IP with the host's IP address.

## Configuration

Edit `.env` file:
```
SERVER_IP=192.168.1.100
SERVER_PORT=8000
```

## Troubleshooting

- Connection issues: Check both devices are on same network and firewall settings
- Resume not working: Use same download folder and verify server is still running
- Slow downloads: Use wired connection and close other network apps

## License

MIT License