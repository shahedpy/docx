# Web Crawling & Web Scraping

## `Wget`

Wget is a command-line utility that can retrieve all kinds of files over the HTTP and FTP protocols. Since websites are served through HTTP and most web media files are accessible through HTTP or FTP, this makes Wget an excellent tool for downloading entire websites.  

Wget comes bundled with most Unix-based systems. While Wget is typically used to download single files, it can also be used to recursively download all pages and files that are found through an initial page:

```bash
wget -r -p https://www.makeuseof.com
```

- `-r` → Recursive download  
Enables crawling of links found within the page and downloads them recursively.

- `-p` → Download all page requisites  
Downloads all assets required to properly display the page (CSS, JS, images, fonts, etc.).  

However, some sites may detect and prevent what you're trying to do because ripping a website can cost them a lot of bandwidth. To get around this, you can disguise yourself as a web browser with a user agent string:

```
wget -r -p -U Mozilla <WEBSITE>
```

If you want to be polite, you should also limit your download speed, so you don't hog the web server's bandwidth. Plus, you can pause between each download, so you don't overwhelm the web server with too many requests. Use this command:

```
wget -r -p -U Mozilla --wait=10 --limit-rate=35K https://www.thegeekstuff.com
```

```
wget -O path/to/local.copy http://www.brainpickings.org/
```

- `-O` → Save output to specific filename



```
wget -r -np -nH --cut-dirs=1 -R "index.html*" https://ex-coders.com/
```

```
wget -m -np https://ex-coders.com/
```
