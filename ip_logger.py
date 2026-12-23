
from flask import Flask, request, render_template_string
from datetime import datetime
from ipaddress import ip_address
from threading import Lock

app = Flask(__name__)
lock = Lock()

LOG_FILE = "visitors.log"

HTML = """
<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kopi Teduh</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&amp;family=Figtree:wght@400;700&amp;display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0}
a{color:inherit;text-decoration:none}
a:hover{opacity:.75}
.s1{background:#eef3ec;color:#14392b;font-family:Figtree,sans-serif}
.s2{max-width:1120px;margin:0 auto;padding:24px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px}
.s3{font:700 28px Bricolage Grotesque,sans-serif}
.s4{display:flex;gap:28px}
.s5{max-width:1120px;margin:0 auto;padding:40px 24px 80px;display:flex;flex-wrap:wrap;align-items:center;gap:48px}
.s6{flex:1 1 440px}
.s7{font:700 clamp(44px,7vw,84px)/1.02 Bricolage Grotesque,sans-serif;margin:0 0 24px}
.s8{font-size:21px;line-height:1.6;margin:0 0 32px}
.s9{display:inline-flex;align-items:center;min-height:52px;padding:0 28px;border-radius:999px;text-decoration:none;font-weight:700;background:#14392b;color:#fff}
.s10{flex:1 1 360px;aspect-ratio:4/5;max-height:520px;border-radius:240px 240px 16px 16px;background:#cbd9ce;display:flex;align-items:center;justify-content:center}
.s11{background:#fff;padding:72px 24px}
.s12{max-width:1072px;margin:0 auto}
.s13{font:700 44px Bricolage Grotesque,sans-serif;margin:0 0 32px}
.s14{display:flex;flex-wrap:wrap;gap:56px}
.s15{flex:1 1 280px}
.s16{font:700 26px Bricolage Grotesque,sans-serif;margin:0 0 8px}
.s17{display:flex;justify-content:space-between;gap:16px;padding:18px 0;border-bottom:1px solid #b9c9bd;font-size:19px}
.s18{background:#14392b;color:#eef3ec;padding:64px 24px}
.s19{max-width:1072px;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:32px}
.s20{font:700 36px Bricolage Grotesque,sans-serif;margin:0 0 12px}
.s21{margin:0;font-size:19px;line-height:1.7}
.s22{display:inline-flex;align-items:center;min-height:52px;padding:0 28px;border-radius:999px;text-decoration:none;font-weight:700;background:#ffc857;color:#14392b}
</style>
</head>
<body>
<div class="s1">
<header class="s2">
<b class="s3">Kopi Teduh</b>
<nav class="s4">
<a href="#menu">Menu</a>
<a href="#mampir">Lokasi</a>
</nav>
</header>
<section class="s5">
<div class="s6">
<h1 class="s7">Duduk dulu, kopinya nyusul.</h1>
<p class="s8">Kopi seduh, camilan hangat, meja teduh kerja semangat.</p>
<a href="#menu" class="s9">Lihat menu</a>
</div>
<div class="s10">HIHU</div>
</section>
<section id="menu" class="s11">
<div class="s12">
<h2 class="s13">Menu hari ini</h2>
<div class="s14">
<div class="s15">
<h3 class="s16">Minuman</h3>
<div class="s17">
<span>Es kopi susu aren</span>
<b>18k</b>
</div>
<div class="s17">
<span>Americano</span>
<b>15k</b>
</div>
<div class="s17">
<span>Matcha latte</span>
<b>22k</b>
</div>
<div class="s17">
<span>Teh serai</span>
<b>12k</b>
</div>
</div>
<div class="s15">
<h3 class="s16">Camilan</h3>
<div class="s17">
<span>Pisang goreng keju</span>
<b>16k</b>
</div>
<div class="s17">
<span>Roti bakar cokelat</span>
<b>15k</b>
</div>
<div class="s17">
<span>Singkong goreng</span>
<b>13k</b>
</div>
<div class="s17">
<span>Kentang goreng</span>
<b>17k</b>
</div>
</div>
</div>
</div>
</section>
<footer id="mampir" class="s18">
<div class="s19">
<div>
<h2 class="s20">Mampir, yuk</h2>
<p class="s21">• Surabaya Barat<br>• 24 Jam</p>
</div>
<a href="#mampir" class="s22">Pesan meja</a>
</div>
</footer>
</div>
</body>
</html>
"""


def get_client_ip():
    remote = request.remote_addr or "unknown"

    # Trust Cloudflare header only for local tunnel connections
    if remote in ("127.0.0.1", "::1"):
        cf_ip = request.headers.get("CF-Connecting-IP")

        if cf_ip:
            try:
                return str(ip_address(cf_ip.strip()))
            except ValueError:
                pass

    return remote


def classify_ip(ip):
    try:
        obj = ip_address(ip)

        if obj.is_private:
            return "PRIVATE / LAN"
        elif obj.is_global:
            return "PUBLIC"
        elif obj.is_loopback:
            return "LOOPBACK"
        else:
            return "OTHER"

    except ValueError:
        return "UNKNOWN"


def save_log(data):
    with lock:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(data + "\n")


@app.route("/")
def index():
    print("[DEBUG] REMOTE_ADDR:", request.remote_addr)
    print("[DEBUG] CF_CONNECTING_IP:",
          request.headers.get("CF-Connecting-IP"))

    ip = get_client_ip()
    timestamp = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )
    agent = request.headers.get("User-Agent", "Unknown")
    category = classify_ip(ip)

    log = (
        f"[{timestamp}] "
        f"IP={ip} | "
        f"TYPE={category} | "
        f"UA={agent}"
    )

    save_log(log)

    print("\n" + "=" * 60)
    print("[+] NEW CONNECTION")
    print(f"[TIME] {timestamp}")
    print(f"[IP]   {ip}")
    print(f"[TYPE] {category}")
    print(f"[UA]   {agent}")
    print("=" * 60)

    return render_template_string(HTML)


@app.route("/health")
def health():
    return {"status": "online"}


if __name__ == "__main__":
    print("=" * 50)
    print(" FARELOUZY | IP LOGGER v1.0")
    print("=" * 50)
    print("[+] Server starting...")
    print("[+] LAN: http://0.0.0.0:8080")
    print("[+] Press CTRL+C to stop")
    print("=" * 50)

    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False,
        threaded=True
    )
