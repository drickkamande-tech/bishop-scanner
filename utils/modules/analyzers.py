
from bs4 import BeautifulSoup

SECURITY_HEADERS = {
    "Strict-Transport-Security":
        "HTTP Strict Transport Security is missing.",
    "Content-Security-Policy":
        "Content Security Policy is missing.",
    "X-Content-Type-Options":
        "MIME sniffing protection is missing.",
    "Referrer-Policy":
        "Referrer Policy is missing.",
    "Permissions-Policy":
        "Permissions Policy is missing."
}

def analyze_headers(headers):
    findings = []

    for header, description in SECURITY_HEADERS.items():
        if header not in headers:
            findings.append({
                "name": "Missing Security Header",
                "severity": "MEDIUM",
                "evidence": header,
                "description": description
            })

    return findings


def analyze_cookies(response):
    findings = []

    for cookie in response.cookies:
        if not cookie.secure:
            findings.append({
                "name": "Cookie Missing Secure Attribute",
                "severity": "MEDIUM",
                "evidence": cookie.name,
                "description":
                    "Cookie was not marked Secure."
            })

        if "httponly" not in cookie._rest:
            findings.append({
                "name": "Cookie Missing HttpOnly Attribute",
                "severity": "LOW",
                "evidence": cookie.name,
                "description":
                    "Cookie was not marked HttpOnly."
            })

        if not cookie._rest.get("SameSite"):
            findings.append({
                "name": "Cookie Missing SameSite Attribute",
                "severity": "LOW",
                "evidence": cookie.name,
                "description":
                    "Cookie has no explicitly detected SameSite attribute."
            })

    return findings


def analyze_technology(headers, html):
    technologies = []

    server = headers.get("Server")
    powered = headers.get("X-Powered-By")

    if server:
        technologies.append({
            "type": "Web Server",
            "value": server
        })

    if powered:
        technologies.append({
            "type": "Technology Indicator",
            "value": powered
        })

    soup = BeautifulSoup(html, "html.parser")

    generator = soup.find("meta", attrs={"name": "generator"})

    if generator and generator.get("content"):
        technologies.append({
            "type": "CMS / Generator",
            "value": generator["content"]
        })

    return technologies


def analyze_forms(html):
    soup = BeautifulSoup(html, "html.parser")
    results = []

    for form in soup.find_all("form"):
        password_field = form.find(
            "input", {"type": "password"}
        )

        results.append({
            "method": form.get("method", "GET").upper(),
            "action": form.get("action", ""),
            "contains_password_field": password_field is not None,
            "finding": (
                "Review password form transport and CSRF protections."
                if password_field else "No password field detected."
            )
        })

    return results
