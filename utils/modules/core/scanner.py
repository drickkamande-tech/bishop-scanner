
import requests
from datetime import datetime, timezone

from modules.analyzers import (
    analyze_headers,
    analyze_cookies,
    analyze_technology,
    analyze_forms
)

class BishopScanner:

    def __init__(self, target, timeout=10):
        self.target = target
        self.timeout = timeout

    def run(self):
        print("\n[*] Initializing BISHOP SCANNER...")
        print("[*] Performing passive HTTP assessment...")

        response = requests.get(
            self.target,
            timeout=self.timeout,
            allow_redirects=False,
            verify=True,
            headers={
                "User-Agent": "BishopScanner/1.0 (Authorized Security Assessment)"
            },
            stream=True
        )

        try:
            if response.status_code >= 300:
                raise ValueError(
                    f"Target returned HTTP {response.status_code}. "
                    "Redirects and error responses are not followed."
                )

            content_type = response.headers.get(
                "Content-Type", ""
            ).lower()

            if "text/html" not in content_type:
                raise ValueError(
                    "Target did not return an HTML document."
                )

            body = response.raw.read(
                1024 * 1024,
                decode_content=True
            ).decode("utf-8", errors="replace")

            findings = analyze_headers(response.headers)

            findings.extend(analyze_cookies(response))

            technologies = analyze_technology(
                response.headers, body
            )

            forms = analyze_forms(body)

            print(f"[+] HTTP Status: {response.status_code}")
            print(f"[+] Findings: {len(findings)}")
            print(f"[+] Forms discovered: {len(forms)}")

            return {
                "tool": "BISHOP SCANNER",
                "version": "1.0.0",
                "target": self.target,
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "http_status": response.status_code,
                "findings": findings,
                "technologies": technologies,
                "forms": forms
            }

        finally:
            response.close()
