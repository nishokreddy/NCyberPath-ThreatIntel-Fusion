# 🛡️ Threat Intelligence Fusion Platform

Enterprise-grade SOC threat intelligence platform with IOC enrichment, scoring, correlation, and a full dashboard UI.

---

## Features

| Module | Capability |
|---|---|
| **Ingestion** | VirusTotal API, AbuseIPDB API, RSS/CVE feeds |
| **Classification** | Auto-detects IP, domain, hash (MD5/SHA1/SHA256/SHA512), URL |
| **Enrichment** | GeoIP (ipinfo.io), ASN/ISP, WHOIS, VT analysis, AbuseIPDB score |
| **Scoring** | Dynamic 0–100 score with Critical/High/Medium/Low severity |
| **Correlation** | Cross-source IOC linking, relationship graph |
| **API** | FastAPI backend with Swagger docs at `/docs` |
| **Dashboard** | Streamlit UI with dark Pavyon-inspired theme |
| **Bulk Scan** | CSV/Excel upload → inline console view or async job |
| **Export** | Dark-themed Excel report + landscape PDF report |

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Add API Keys
Edit `.env`:
```env
VIRUSTOTAL_API_KEY=your_vt_key_here
ABUSEIPDB_API_KEY=your_abuse_key_here
IPINFO_TOKEN=your_ipinfo_token_here
```

**Where to get free API keys:**
- VirusTotal: https://www.virustotal.com/gui/my-apikey (free tier: 500 lookups/day)
- AbuseIPDB: https://www.abuseipdb.com/account/api (free tier: 1000 checks/day)
- IPInfo: https://ipinfo.io/account/token (free tier: 50,000 requests/month)

### 3. Start Everything (One Command)
```bash
python run.py
```

Or separately:
```bash
# Terminal 1 — Backend API
python backend/main.py

# Terminal 2 — Dashboard
streamlit run dashboard/app.py
```

### 4. Open Browser
- **Dashboard**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs

---

## Bulk Scan CSV Format

Create a CSV/Excel file with a column named `ioc`, `value`, `indicator`, `ip`, `domain`, `hash`, or `url`:

```csv
ioc
185.220.101.47
evil-phishing-site.com
d41d8cd98f00b204e9800998ecf8427e
https://malware.host/payload.exe
```

The platform auto-detects the IOC type for each entry.

### Output Options
After scan you can:
1. **View in console** — results table shown directly in the dashboard
2. **Download Excel** — dark-themed, color-coded by severity, with summary sheet
3. **Download PDF** — landscape A4 report with full enrichment data

---

## API Reference

| Endpoint | Description |
|---|---|
| `GET /ioc/{value}` | Look up & enrich a single IOC |
| `GET /search?type=ip&q=...&severity=High` | Search IOCs |
| `GET /top-threats?limit=20` | Top scored threats |
| `GET /correlations/{value}` | IOC correlations |
| `GET /stats` | Platform statistics |
| `POST /scan/inline` | Synchronous file scan (≤50 IOCs) |
| `POST /scan/bulk` | Async file scan (any size) |
| `GET /scan/status/{job_id}` | Poll async job status |
| `GET /export/{job_id}/excel` | Download Excel report |
| `GET /export/{job_id}/pdf` | Download PDF report |

Full interactive docs: http://localhost:8000/docs

---

## Threat Scoring Logic

| Signal | Max Points |
|---|---|
| VirusTotal malicious detections | 40 |
| VirusTotal suspicious detections | 10 |
| AbuseIPDB confidence score | 25 |
| Multi-source correlation bonus | 15 |
| High-risk country (RU, CN, KP, IR…) | 10 |
| High-risk ISP / bulletproof hosting | 5 |
| TOR exit node | 10 |

**Severity thresholds:** Critical ≥75 · High ≥50 · Medium ≥25 · Low >0

---

## Project Structure

```
threat_intel_platform/
├── backend/
│   ├── main.py              # FastAPI app + all endpoints
│   ├── config.py            # Settings / env vars
│   ├── core/
│   │   ├── classifier.py    # IOC type auto-detection
│   │   ├── enrichment.py    # Enrichment orchestration engine
│   │   └── scoring.py       # Threat scoring algorithm
│   ├── models/
│   │   ├── database.py      # SQLAlchemy ORM models
│   │   └── schemas.py       # Pydantic request/response schemas
│   └── services/
│       ├── ioc_service.py   # IOC CRUD + business logic
│       ├── virustotal.py    # VirusTotal API integration
│       ├── abuseipdb.py     # AbuseIPDB API integration
│       ├── geoip.py         # GeoIP + WHOIS services
│       ├── feeds.py         # RSS / threat feed ingestion
│       └── export.py        # Excel + PDF report generation
├── dashboard/
│   └── app.py               # Streamlit UI (6 pages)
├── data/
│   ├── threat_intel.db      # SQLite database (auto-created)
│   └── sample_iocs.csv      # Sample IOC list for testing
├── .env                     # API keys + config
├── requirements.txt
├── run.py                   # One-command launcher
└── README.md
```
## Project Dashboards

<img width="1919" height="892" alt="image" src="https://github.com/user-attachments/assets/75cb2185-9e95-4ef0-9ad5-852522c09614" 

<img width="1912" height="894" alt="image" src="https://github.com/user-attachments/assets/768b3ef7-8a4f-41d4-874a-5e907e3a1ed1" />
<img width="1917" height="901" alt="image" src="https://github.com/user-attachments/assets/f9292768-6ba0-4df3-90e0-cba118e14b99" />
<img width="1887" height="891" alt="image" src="https://github.com/user-attachments/assets/c004a5e4-10dc-40c0-9cc8-c488a7b4dc42" />
<img width="1881" height="888" alt="image" src="https://github.com/user-attachments/assets/3cd83927-8772-49a3-8d82-748148f27319" />



