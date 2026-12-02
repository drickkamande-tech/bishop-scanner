
# BISHOP SCANNER

### SHADOW BISHOPS SECURITY ENGINE

**Advanced Web Security Assessment Tool**

BISHOP SCANNER is a Python-based command-line web security assessment utility developed for Kali Linux.

It provides structured inspection of HTTP security configurations, cookie attributes, technology indicators and HTML forms, helping website owners and security researchers identify potential security weaknesses.

---

## PROJECT INFORMATION

| Property | Details |
|---|---|
| Project | BISHOP SCANNER |
| Developer | SHADOW BISHOPS [WU MING ][ Drick] |
| Version | 1.0.0 |
| Language | Python 3 |
| Platform | Kali Linux |
| Interface | Standalone CLI |
| License | MIT |

## FEATURES

- HTTP response analysis
- Security header inspection
- Cookie security attribute checks
- Technology fingerprinting
- HTML form discovery
- HTTPS certificate verification
- JSON report generation
- HTML report generation
- Structured assessment evidence

## REQUIREMENTS

- Kali Linux or compatible Linux distribution
- Python 3
- pip
- Internet connection

## INSTALLATION

Clone the repository:

```bash
git clone https://github.com/drickkamande-tech/bishop-scanner.git
```

Enter the project:

```bash
cd bishop-scanner
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## USAGE

Display help:

```bash
python3 main.py --help
```

Perform an authorized assessment:

```bash
python3 main.py scan https://YOUR-OWN-DOMAIN.com --authorized
```

Generate JSON:

```bash
python3 main.py scan https://YOUR-OWN-DOMAIN.com --authorized --format json
```

Generate HTML:

```bash
python3 main.py scan https://YOUR-OWN-DOMAIN.com --authorized --format html
```

## REPORTING

Generated assessment reports are stored inside:

```text
reports/
```

Supported formats:

- JSON
- HTML

## PROJECT ROADMAP

- [x] Initial CLI architecture
- [x] HTTP response inspection
- [x] Security header analysis
- [x] Cookie inspection
- [x] HTML form discovery
- [x] Basic report generation
- [ ] Expanded TLS analysis
- [ ] Advanced security configuration checks
- [ ] CVE intelligence integration
- [ ] Assessment history

## RESPONSIBLE USE

BISHOP SCANNER is intended for authorized security assessments.

Only assess systems for which you have explicit permission.

The current version performs limited, passive checks and should not be considered a comprehensive vulnerability scanner.

## CONTRIBUTIONS

Contributions, bug reports and feature suggestions are welcome.

Please read CONTRIBUTING.md before submitting changes.

## DEVELOPER

**SHADOW BISHOPS**[WU MING] Drick-Kamande

Intelligence. Precision. Security.

GitHub: https://github.com/drickkamande-tech

---

Copyright (c) 2026 SHADOW BISHOPS
