"""
Simple OSINT Scanner — Free Version
Prepared by: Nasir Naqvi
"""

import requests
import dns.resolver
import sqlite3
import json
import sys
import time
from pathlib import Path
from datetime import datetime

DB_PATH = Path("data/assets.db")


def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS subdomains (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            domain TEXT,
            subdomain TEXT UNIQUE,
            first_seen TEXT,
            last_seen TEXT
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS ips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subdomain TEXT,
            ip TEXT,
            ports TEXT,
            cves TEXT,
            hostnames TEXT,
            last_seen TEXT
        )
    """)
    conn.commit()
    return conn


def save_subdomain(conn, domain, subdomain):
    now = datetime.utcnow().isoformat()
    c = conn.cursor()
    c.execute("""
        INSERT INTO subdomains (domain, subdomain, first_seen, last_seen)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(subdomain) DO UPDATE SET last_seen = excluded.last_seen
    """, (domain, subdomain, now, now))
    conn.commit()


def save_ip(conn, subdomain, ip, ports, cves, hostnames):
    now = datetime.utcnow().isoformat()
    c = conn.cursor()
    c.execute("""
        INSERT INTO ips (subdomain, ip, ports, cves, hostnames, last_seen)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (subdomain, ip, json.dumps(ports), json.dumps(cves),
          json.dumps(hostnames), now))
    conn.commit()


def find_subdomains(domain):
    """Get subdomains from Cert Spotter (free, no key required)."""
    print(f"[1/3] Querying Cert Spotter for subdomains of {domain}...")
    url = (f"https://api.certspotter.com/v1/issuances?"
           f"domain={domain}&include_subdomains=true&expand=dns_names")
    try:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        print(f"  Error: {e}")
        return []

    subs = set()
    for entry in data:
        for name in entry.get("dns_names", []):
            name = name.strip().lower()
            if name and "*" not in name and name.endswith(domain):
                subs.add(name)
    print(f"  Found {len(subs)} unique subdomains")
    return sorted(subs)


def resolve_ip(subdomain):
    try:
        answers = dns.resolver.resolve(subdomain, "A")
        return [str(a) for a in answers]
    except Exception:
        return []


def enrich_ip(ip):
    try:
        r = requests.get(f"https://internetdb.shodan.io/{ip}", timeout=20)
        if r.status_code == 200:
            data = r.json()
            return {
                "ports": data.get("ports", []),
                "cves": data.get("vulns", []),
                "hostnames": data.get("hostnames", []),
            }
    except Exception:
        pass
    return {"ports": [], "cves": [], "hostnames": []}


def main():
    if len(sys.argv) < 2:
        print("Usage: python scan.py <domain>")
        print("Example: python scan.py example.com")
        return

    domain = sys.argv[1].lower().strip()
    print(f"\n=== Scanning {domain} ===\n")

    conn = init_db()
    subs = find_subdomains(domain)

    if not subs:
        print("No subdomains found.")
        return

    print(f"\n[2/3] Resolving {len(subs)} subdomains to IPs...")
    ip_map = {}
    for sub in subs:
        save_subdomain(conn, domain, sub)
        ips = resolve_ip(sub)
        if ips:
            ip_map[sub] = ips
            print(f"  {sub} -> {', '.join(ips)}")
        time.sleep(0.05)

    print(f"\n[3/3] Enriching {len(ip_map)} IPs via InternetDB (free)...")
    total_ports = 0
    total_cves = 0
    for sub, ips in ip_map.items():
        for ip in ips:
            info = enrich_ip(ip)
            save_ip(conn, sub, ip, info["ports"], info["cves"],
                    info["hostnames"])
            total_ports += len(info["ports"])
            total_cves += len(info["cves"])
            if info["ports"] or info["cves"]:
                print(f"  {ip}: {len(info['ports'])} ports, "
                      f"{len(info['cves'])} CVEs")
            time.sleep(0.3)

    conn.close()

    print(f"\n=== Scan complete ===")
    print(f"Subdomains: {len(subs)}")
    print(f"IPs: {sum(len(v) for v in ip_map.values())}")
    print(f"Open ports: {total_ports}")
    print(f"Known CVEs: {total_cves}")
    print(f"\nData saved to: {DB_PATH}")


if __name__ == "__main__":
    main()