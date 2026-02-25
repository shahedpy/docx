# Web Crawling & Web Scraping

## Using `wget` for Recursive Download

`wget` is a non-interactive command-line utility used to download files from HTTP, HTTPS, and FTP servers. It is commonly used for basic web crawling and website mirroring.

## Basic Recursive Command

```bash
wget -r -p <WEBSITE>
```

### Option Breakdown

- `-r` → Recursive download  
Enables crawling of links found within the page and downloads them recursively.

- `-p` → Download all page requisites  
Downloads all assets required to properly display the page (CSS, JS, images, fonts, etc.).

```
wget -r -p -U Mozilla <WEBSITE>
```
