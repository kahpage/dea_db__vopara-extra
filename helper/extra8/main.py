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
    raw_url = "http://ttc.ninja-web.net/nagoya-doujin-fes/190519_circle-list.pdf"
    
    pdf_path = retrieve_pdf_fetch_if_needed(raw_url)
    circles = []

    current_event = None

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if not table or len(table) < 2:
                    continue
                
                
                # header_row = table[0]
                # # The first row spans columns and contains the event name
                # event_name = sanitize_string(header_row[0]).replace("（左下からの続き）", "").strip()
                
                
                # print(f"Processing sub-event: {event_name}")
                
                # Rows after the header row (header_row, then column labels, then data)
                # Looking at the inspection, row 1 is 'サークル名', 'ペンネーム・P名', '配置'
                for row in table:
                    if len(row) != 5:
                        print(f"WARNING: invalid row (expected 5 columns, got {len(row)}): {row}")
                        continue
                    
                    circle_name = sanitize_string(row[0])
                    pen_name = sanitize_string(row[1])
                    position_sp = sanitize_string(row[2])
                    position_booth = sanitize_string(row[3])
                    circle_link = sanitize_string(row[4])
                    position = f"SP数{position_sp}, {position_booth}".strip()
                    if "サークル名" in circle_name or "ペンネーム・P名" in pen_name:
                        # This is a header row, skip it
                        continue

                    if circle_name and (pen_name == position_sp == position_booth == circle_link == ""):
                        # This is a new sub-event header row
                        current_event = circle_name
                        print(f"Found new sub-event: {current_event}")
                        continue
                    # Check if it's a PARADISE event
                    if "PARADISE" not in current_event.upper() or "UTAU" in current_event.upper():
                        print(f"Skipping event: {current_event}")
                        continue
                    
                    # if not circle_name or circle_name == "予備スペース":
                    #     continue
                    
                    comment_parts: list[str] = [f"Sub-event: {current_event}"]
                    
                    circle = Circle(
                        aliases=[circle_name],
                        pen_names=[pen_name] if pen_name else None,
                        position=f"{position}",
                        comments=", ".join(comment_parts),
                        links=[circle_link] if circle_link else None,
                    )
                    circles.append(circle)

    # Save the extracted circle information to a JSON file
    with open(PATH_CIRCLES_JSON, "w", encoding="utf-8") as f:
        json.dump([c.get_json() for c in circles], f, ensure_ascii=False, indent=2)
    print(f"Saved {len(circles)} circles to {PATH_CIRCLES_JSON}")


if __name__ == "__main__":
    main()
