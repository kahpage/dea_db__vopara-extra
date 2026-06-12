import sys
import json
from pathlib import Path
from typing import Any
import requests
import re
import pdfplumber

# Add project root to sys.path (find the directory containing db_structs.py)
_root = Path(__file__).resolve().parent
while _root.parent != _root:
    if (_root / "db_structs.py").exists():
        if str(_root) not in sys.path:
            sys.path.append(str(_root))
        break
    _root = _root.parent

from db_structs import (
    Circle,
)

PATH_EVENT = Path(__file__).parent
PATH_CIRCLES_JSON = PATH_EVENT / "circles.json"
NAME = PATH_EVENT.name


def retrieve_pdf_fetch_if_needed(url: str) -> Path:
    """Retrieve PDF file path for the given URL, fetching the content if necessary."""
    pdf_path = PATH_EVENT / "raw.pdf"
    if not pdf_path.exists():
        print(f"Raw PDF file not found, fetching from {url} ...")
        response = requests.get(url)
        if response.status_code != 200:
            raise Exception(
                f"Failed to retrieve data from {url}, status code: {response.status_code}"
            )
        pdf_path.write_bytes(response.content)
    return pdf_path


def sanitize_string(s: str) -> str:
    if s is None:
        return ""
    s = s.strip()
    s = re.sub(r"[\s\n\t]+", " ", s)
    return s


def main():
    """Create circles.json"""
    print(f"Retrieving circles information for {NAME} ...")
    raw_url = "http://ttc.ninja-web.net/vp-ex/160612_circlelist.pdf"
    
    pdf_path = retrieve_pdf_fetch_if_needed(raw_url)
    circles = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if not table or len(table) < 2:
                    continue
                
                header_row = table[0]
                # The first row spans columns and contains the event name
                event_name = sanitize_string(header_row[0]).replace("（左下からの続き）", "").strip()
                
                # Check if it's a PARADISE event
                if "PARADISE" not in event_name.upper() or "UTAU" in event_name.upper():
                    print(f"Skipping event: {event_name}")
                    continue
                
                print(f"Processing sub-event: {event_name}")
                
                # Rows after the header row (header_row, then column labels, then data)
                # Looking at the inspection, row 1 is 'サークル名', 'ペンネーム・P名', '配置'
                for row in table[2:]:
                    if len(row) < 3:
                        continue
                    
                    circle_name = sanitize_string(row[0])
                    pen_name = sanitize_string(row[1])
                    position = sanitize_string(row[2])
                    
                    if not circle_name or circle_name == "予備スペース":
                        continue
                    
                    comment_parts: list[str] = [f"Sub-event: {event_name}"]
                    
                    
                    circle = Circle(
                        aliases=[circle_name],
                        pen_names=[pen_name] if pen_name else None,
                        position=f"{position}",
                        comments=", ".join(comment_parts),
                    )
                    circles.append(circle)

    # Save the extracted circle information to a JSON file
    with open(PATH_CIRCLES_JSON, "w", encoding="utf-8") as f:
        json.dump([c.get_json() for c in circles], f, ensure_ascii=False, indent=2)
    print(f"Saved {len(circles)} circles to {PATH_CIRCLES_JSON}")


if __name__ == "__main__":
    main()
