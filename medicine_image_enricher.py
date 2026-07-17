#!/usr/bin/env python3
"""
Enrich an Excel inventory sheet with medicine image URLs.

Features:
- Reads a workbook and extracts medicine names from column 0.
- Sanitizes medicine names for better image lookup.
- Queries a public image source (NLM RxImage first, then Google Custom Search if configured).
- Falls back to local placeholder images when no public image is found.
- Saves progress every 50 rows to a checkpoint CSV so the script can resume.
- Optionally downloads found images to a local /images directory.

Usage:
    python medicine_image_enricher.py "MedicentreV3  Inventory.xlsx"
    python medicine_image_enricher.py "MedicentreV3  Inventory.xlsx" --output "MedicentreV3  Inventory_with_images.xlsx" --download-images --delay 1

Environment variables (optional):
    GOOGLE_API_KEY: Google Custom Search API key
    GOOGLE_CX: Google Custom Search Engine ID
"""

from __future__ import annotations

import argparse
import os
import re
import time
from pathlib import Path
from typing import List, Optional
from urllib.parse import quote

import pandas as pd
import requests

from app import create_app
from app.extensions import db
from app.models.medicine import Medicine


DEFAULT_INPUT = "MedicentreV3  Inventory.xlsx"
DEFAULT_OUTPUT = "MedicentreV3  Inventory_with_images.xlsx"
DEFAULT_CHECKPOINT = "medicine_image_checkpoint.csv"
DEFAULT_DELAY = 1.0


def sanitize_name(raw_value: object) -> str:
    """Clean medicine names for better API searching."""
    if raw_value is None:
        return ""

    text = str(raw_value).strip()
    if not text:
        return ""

    text = text.replace('"', ' ').replace('“', ' ').replace('”', ' ')
    text = text.replace('’', "'")
    text = re.sub(r"\s*\([^)]*\)\s*", " ", text)
    text = re.sub(r"\s*\[[^\]]*\]\s*", " ", text)

    # Remove obvious packing / sizing artifacts that usually hurt image search.
    text = re.sub(r"\b\d+(?:\.\d+)?\s*(?:ml|mg|g|mcg|iu|l|cm|inch|inches|s|pcs|pk|pack|box|bottle|bottles|tabs|tab|caps|cap)\b", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"\b\d+(?:\.\d+)?\s*(?:[\"'`]+)\b", " ", text)
    text = re.sub(r"\*\s*\w+", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize_name(value: object) -> str:
    """Return a normalized token string suitable for matching medicine names."""
    text = sanitize_name(value)
    if not text:
        return ""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def find_matching_db_image(raw_name: object, medicine_rows: List[dict]) -> Optional[str]:
    """Find a medicine image from the database using normalized name matching."""
    if not medicine_rows:
        return None

    raw_normalized = normalize_name(raw_name)
    if not raw_normalized:
        return None

    best_match = None
    best_score = -1

    for medicine in medicine_rows:
        candidate_name = medicine.get("name")
        if not candidate_name:
            continue

        candidate_normalized = normalize_name(candidate_name)
        if not candidate_normalized:
            continue

        if raw_normalized == candidate_normalized:
            return medicine.get("image_url")

        if raw_normalized in candidate_normalized or candidate_normalized in raw_normalized:
            score = 100
        else:
            raw_tokens = set(raw_normalized.split())
            candidate_tokens = set(candidate_normalized.split())
            overlap = len(raw_tokens & candidate_tokens)
            score = overlap * 10
            if overlap == 0:
                continue

        if score > best_score:
            best_score = score
            best_match = medicine.get("image_url")

    return best_match


def load_database_medicine_images() -> List[dict]:
    """Load medicine names and image URLs from the app database."""
    try:
        app = create_app()
        with app.app_context():
            medicines = Medicine.query.all()
            return [
                {"name": medicine.name, "image_url": medicine.image_url}
                for medicine in medicines
                if medicine.name
            ]
    except Exception:
        return []


def infer_placeholder_path(name: str) -> str:
    """Return a local placeholder image path for a medicine category."""
    lowered = name.lower()

    if any(keyword in lowered for keyword in ["bandage", "gauze", "plaster", "cotton", "swab", "tape", "adhesive"]):
        return "/images/placeholders/bandage.svg"
    if any(keyword in lowered for keyword in ["inject", "injection", "ampoule", "vial", "vaccine", "needle", "syringe", "insulin"]):
        return "/images/placeholders/injection.svg"
    if any(keyword in lowered for keyword in ["inhaler", "nebulizer", "asthma", "respiratory", "breathing"]):
        return "/images/placeholders/inhaler.svg"
    if any(keyword in lowered for keyword in ["syrup", "solution", "liquid", "drops", "oral", "mixture"]):
        return "/images/placeholders/syrup.svg"
    if any(keyword in lowered for keyword in ["tablet", "tab", "capsule", "caplet", "pill", "softgel"]):
        return "/images/placeholders/tablet.svg"
    if any(keyword in lowered for keyword in ["cream", "ointment", "gel", "lotion", "salve", "balm"]):
        return "/images/placeholders/cream.svg"
    if any(keyword in lowered for keyword in ["baby", "feeding", "bottle", "nipple", "pacifier", "diaper"]):
        return "/images/placeholders/baby.svg"

    return "/images/placeholders/general.svg"


def ensure_placeholder_assets(project_dir: Path) -> Path:
    """Create placeholder SVG assets if they do not already exist."""
    placeholder_dir = project_dir / "images" / "placeholders"
    placeholder_dir.mkdir(parents=True, exist_ok=True)

    placeholders = {
        "general.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#f3f7ff'/><rect x='160' y='160' width='480' height='480' rx='60' fill='#ffffff' stroke='#4f8bff' stroke-width='16'/><rect x='260' y='240' width='280' height='180' rx='30' fill='#4f8bff'/><text x='400' y='460' fill='#ffffff' font-family='Arial' font-size='64' text-anchor='middle'>Rx</text></svg>",
        "tablet.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#f9fbff'/><rect x='220' y='180' width='360' height='440' rx='90' fill='#ffffff' stroke='#4f8bff' stroke-width='16'/><rect x='260' y='220' width='280' height='360' rx='70' fill='#4f8bff'/><circle cx='400' cy='400' r='70' fill='#ffffff'/></svg>",
        "syrup.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#f8fcff'/><rect x='260' y='190' width='280' height='420' rx='50' fill='#ffffff' stroke='#4f8bff' stroke-width='16'/><rect x='300' y='130' width='200' height='90' rx='24' fill='#4f8bff'/><line x1='320' y1='340' x2='480' y2='340' stroke='#4f8bff' stroke-width='20' stroke-linecap='round'/></svg>",
        "cream.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#fff9f4'/><rect x='220' y='180' width='360' height='440' rx='70' fill='#ffffff' stroke='#ff8d3d' stroke-width='16'/><rect x='300' y='240' width='200' height='220' rx='24' fill='#ff8d3d'/><path d='M340 520 c60 36 120 36 180 0' stroke='#ff8d3d' stroke-width='16' fill='none' stroke-linecap='round'/></svg>",
        "injection.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#f7f9ff'/><rect x='310' y='160' width='180' height='470' rx='36' fill='#ffffff' stroke='#4f8bff' stroke-width='16'/><rect x='340' y='120' width='120' height='70' rx='20' fill='#4f8bff'/><rect x='330' y='340' width='140' height='52' rx='26' fill='#4f8bff'/></svg>",
        "inhaler.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#f4fdf8'/><rect x='200' y='200' width='400' height='400' rx='70' fill='#ffffff' stroke='#2ca86f' stroke-width='16'/><rect x='250' y='260' width='300' height='30' rx='15' fill='#2ca86f'/><rect x='250' y='340' width='220' height='30' rx='15' fill='#2ca86f'/></svg>",
        "bandage.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#fffaf2'/><rect x='170' y='170' width='460' height='460' rx='80' fill='#ffffff' stroke='#ff8d3d' stroke-width='16'/><rect x='270' y='270' width='260' height='260' rx='40' fill='#ff8d3d'/><path d='M330 330 l140 140' stroke='#ffffff' stroke-width='18' stroke-linecap='round'/><path d='M470 330 L330 470' stroke='#ffffff' stroke-width='18' stroke-linecap='round'/></svg>",
        "baby.svg": "<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><rect width='800' height='800' fill='#fdf8ff'/><rect x='210' y='180' width='380' height='440' rx='70' fill='#ffffff' stroke='#a96bff' stroke-width='16'/><circle cx='400' cy='360' r='90' fill='#a96bff'/><circle cx='365' cy='350' r='20' fill='#ffffff'/><circle cx='435' cy='350' r='20' fill='#ffffff'/></svg>",
    }

    for filename, content in placeholders.items():
        file_path = placeholder_dir / filename
        if not file_path.exists():
            file_path.write_text(content, encoding='utf-8')

    return placeholder_dir


def build_search_queries(sanitized_name: str) -> List[str]:
    """Build a list of candidate search queries for a medicine name."""
    if not sanitized_name:
        return []

    cleaned = re.sub(r"\s+", " ", sanitized_name).strip()
    parts = [part for part in cleaned.split() if len(part) > 1]
    queries = [cleaned]

    if len(parts) > 1:
        queries.append(" ".join(parts[:2]))
    if len(parts) > 2:
        queries.append(" ".join(parts[:3]))

    return list(dict.fromkeys(queries))


def search_public_image(query: str) -> Optional[str]:
    """Try NLM RxImage first, then Google Custom Search if configured."""
    headers = {"User-Agent": "Mozilla/5.0"}

    # 1) NLM RxImage API
    try:
        url = f"https://rximage.nlm.nih.gov/api/rximage/1/rxnav?name={quote(query)}"
        response = requests.get(url, headers=headers, timeout=20)
        if response.ok:
            data = response.json()
            images = data.get("nlmRxImages") or []
            for item in images:
                for field in ["imageUrl", "image_url", "imageurl", "url"]:
                    value = item.get(field)
                    if value:
                        return value
    except Exception:
        pass

    # 2) Google Custom Search (optional)
    api_key = os.getenv("GOOGLE_API_KEY")
    cx = os.getenv("GOOGLE_CX")
    if api_key and cx:
        try:
            url = (
                "https://www.googleapis.com/customsearch/v1"
                f"?key={api_key}&cx={cx}&q={quote(query)}&searchType=image&imgType=photo&num=1"
            )
            response = requests.get(url, headers=headers, timeout=20)
            if response.ok:
                data = response.json()
                items = data.get("items") or []
                if items:
                    return items[0].get("link")
        except Exception:
            pass

    return None


def download_image(image_url: str, destination: Path) -> Optional[str]:
    """Download an image and return the local path if successful."""
    try:
        response = requests.get(image_url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code != 200:
            return None
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(response.content)
        return str(destination)
    except Exception:
        return None


def save_checkpoint(df: pd.DataFrame, checkpoint_path: Path) -> None:
    """Persist the current progress to a CSV checkpoint file."""
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    checkpoint_df = df[["Sanitized_Name", "Image_URL"]].copy() if {"Sanitized_Name", "Image_URL"}.issubset(df.columns) else df.copy()
    checkpoint_df.to_csv(checkpoint_path, index=False)


def load_checkpoint(df: pd.DataFrame, checkpoint_path: Path) -> None:
    """Restore progress from a checkpoint file if present."""
    if not checkpoint_path.exists():
        return

    try:
        checkpoint_df = pd.read_csv(checkpoint_path)
    except Exception:
        return

    if "Image_URL" not in checkpoint_df.columns:
        return

    for idx in range(min(len(df), len(checkpoint_df))):
        candidate = checkpoint_df.iloc[idx].get("Image_URL")
        if pd.notna(candidate) and str(candidate).strip():
            df.at[idx, "Image_URL"] = candidate
            if "Sanitized_Name" in checkpoint_df.columns:
                df.at[idx, "Sanitized_Name"] = checkpoint_df.iloc[idx].get("Sanitized_Name")


def enrich_excel(input_path: str, output_path: str, download_images: bool, delay: float, checkpoint_path: str, resume: bool) -> None:
    input_file = Path(input_path)
    output_file = Path(output_path)
    checkpoint_file = Path(checkpoint_path)
    project_dir = Path(__file__).resolve().parent

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    df = pd.read_excel(input_file, sheet_name=0)
    if df.empty:
        raise ValueError("The Excel file is empty.")

    if "Image_URL" not in df.columns:
        df["Image_URL"] = ""
    if "Sanitized_Name" not in df.columns:
        df["Sanitized_Name"] = ""

    if resume:
        load_checkpoint(df, checkpoint_file)

    placeholder_dir = ensure_placeholder_assets(project_dir)
    images_dir = project_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    database_medicines = load_database_medicine_images()

    for idx, row in df.iterrows():
        if pd.notna(row.get("Image_URL")) and str(row.get("Image_URL")).strip():
            continue

        raw_name = df.iloc[idx, 0] if len(df.columns) > 0 else ""
        sanitized_name = sanitize_name(raw_name)
        df.at[idx, "Sanitized_Name"] = sanitized_name

        if not sanitized_name:
            df.at[idx, "Image_URL"] = infer_placeholder_path("")
            continue

        database_image_url = find_matching_db_image(raw_name, database_medicines)
        if database_image_url:
            df.at[idx, "Image_URL"] = database_image_url
            if idx % 50 == 0 or idx == len(df) - 1:
                save_checkpoint(df, checkpoint_file)
                print(f"Processed {idx + 1}/{len(df)} rows...")
            continue

        image_url = None
        for search_query in build_search_queries(sanitized_name):
            image_url = search_public_image(search_query)
            if image_url:
                break
            if delay > 0:
                time.sleep(delay)

        if not image_url:
            image_url = infer_placeholder_path(sanitized_name)
            df.at[idx, "Image_URL"] = image_url
        elif download_images:
            safe_name = re.sub(r"[^a-zA-Z0-9._-]+", "_", sanitized_name).strip("_") or "medicine"
            destination = images_dir / f"{safe_name}.jpg"
            downloaded_path = download_image(image_url, destination)
            if downloaded_path:
                df.at[idx, "Image_URL"] = str(Path(downloaded_path).relative_to(project_dir))
            else:
                df.at[idx, "Image_URL"] = image_url
        else:
            df.at[idx, "Image_URL"] = image_url

        if idx % 50 == 0 or idx == len(df) - 1:
            save_checkpoint(df, checkpoint_file)
            print(f"Processed {idx + 1}/{len(df)} rows...")

    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output_file, index=False)
    save_checkpoint(df, checkpoint_file)
    print(f"Completed. Saved output to {output_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Enrich an Excel inventory sheet with medicine image URLs")
    parser.add_argument("input_file", nargs="?", default=DEFAULT_INPUT, help="Path to the Excel workbook")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, help="Path to the output Excel workbook")
    parser.add_argument("--checkpoint", default=DEFAULT_CHECKPOINT, help="Checkpoint CSV file path")
    parser.add_argument("--download-images", action="store_true", help="Download found images locally into /images")
    parser.add_argument("--delay", type=float, default=DEFAULT_DELAY, help="Delay in seconds between API requests")
    parser.add_argument("--no-resume", action="store_true", help="Ignore any existing checkpoint file")
    args = parser.parse_args()

    resume = not args.no_resume
    enrich_excel(
        input_path=args.input_file,
        output_path=args.output,
        download_images=args.download_images,
        delay=args.delay,
        checkpoint_path=args.checkpoint,
        resume=resume,
    )


if __name__ == "__main__":
    main()
