
import json
import html
from pathlib import Path
from datetime import datetime, timezone

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

def save_report(results, output_format):
    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    filename = f"bishop_report_{timestamp}"

    if output_format == "json":
        path = REPORT_DIR / f"{filename}.json"

        path.write_text(
            json.dumps(results, indent=4),
            encoding="utf-8"
        )

    else:
        path = REPORT_DIR / f"{filename}.html"

        findings = ""

        for finding in results["findings"]:
            findings += f"""
            <tr>
                <td>{html.escape(finding['name'])}</td>
                <td>{html.escape(finding['severity'])}</td>
                <td>{html.escape(finding['description'])}</td>
                <td>{html.escape(finding['evidence'])}</td>
            </tr>
            """

        document = f"""
        <!DOCTYPE html>
        <html>
        <head>
        <meta charset="UTF-8">
        <title>BISHOP SCANNER REPORT</title>
        <style>
        body {{
            background: #101010;
            color: #eee;
            font-family: Arial, sans-serif;
            padding: 30px;
        }}
        h1 {{ color: #00dc82; }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        td, th {{
            border: 1px solid #444;
            padding: 12px;
            text-align: left;
        }}
        th {{ background: #202020; }}
        </style>
        </head>
        <body>
        <h1>BISHOP SCANNER</h1>
        <h3>Security Assessment Report</h3>
        <p>Target: {html.escape(results['target'])}</p>
        <p>Timestamp: {html.escape(results['timestamp'])}</p>
        <p>HTTP Status: {results['http_status']}</p>
        <table>
        <tr>
        <th>Finding</th><th>Severity</th>
        <th>Description</th><th>Evidence</th>
        </tr>
        {findings}
        </table>
        </body>
        </html>
        """

        path.write_text(document, encoding="utf-8")

    return str(path)
