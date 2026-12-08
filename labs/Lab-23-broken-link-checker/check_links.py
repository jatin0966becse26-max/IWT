# Experiment 23: Simple broken-link checker for the website
# Usage: start the local server, then run:  python check_links.py
import re
import urllib.error
import urllib.request
from urllib.parse import urljoin

START = "http://127.0.0.1:5500/index.html"


def status_of(url):
    """Return the HTTP status code of a URL (404, 200, ...)."""
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read().decode("utf-8", "ignore")
            return response.status, data
    except urllib.error.HTTPError as error:
        return error.code, ""


code, html = status_of(START)
links = re.findall(r'(?:href|src|srcset|poster)="([^"]+)"', html)

broken = 0
print("Checking", len(set(links)), "links on", START)
for link in sorted(set(links)):
    if link.startswith(("#", "mailto:", "tel:")):
        continue                          # same-page links are skipped
    url = urljoin(START, link)
    code, _ = status_of(url)
    result = "OK" if code < 400 else "BROKEN"
    print(f"{code}  {result:6}  {link}")
    if code >= 400:
        broken += 1

print("Broken links found:", broken)
<!-- UPDATE: favicon added (browser was getting 404 for it) -->
<link rel="icon" type="image/png" href="images/favicon.png">
<!-- UPDATE: new notice added -->
<p class="notice"><strong>Update:</strong> Registrations extended
   till 18 November 2026.</p>
<!-- UPDATE: new row added to the schedule -->
<tr><td>23 Nov</td><td>Prize Distribution</td><td>4:00 PM</td>
    <td>Main Auditorium</td></tr>
/* UPDATE: style for the new notice */
.notice { margin: 15px 0 0; padding: 10px 15px; border-radius: 6px;
          background: #fff3cd; border-left: 5px solid #ff9800; }
