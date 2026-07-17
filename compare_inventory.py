#!/usr/bin/env python3
import argparse
import re
from app import create_app
from app.extensions import db
from app.models.medicine import Medicine


def normalize_name(name: str) -> str:
    if name is None:
        return ""
    name = name.strip().lower()
    # Normalize common formatting issues and punctuation.
    name = name.replace('"', '').replace("'", '').replace('`', '')
    name = name.replace('+', ' ').replace('/', ' ').replace('&', ' ').replace('%', ' ')
    name = re.sub(r'\[[^\]]*\]', ' ', name)
    name = re.sub(r'\([^\)]*\)', ' ', name)
    name = re.sub(r'[^a-z0-9 ]+', ' ', name)
    name = re.sub(r'\s+', ' ', name)
    return name.strip()


def extract_inventory_name(raw_line: str) -> str:
    raw_line = raw_line.strip()
    if not raw_line:
        return ''
    parts = re.split(r'\t+| {2,}', raw_line, maxsplit=1)
    if parts:
        return parts[0].strip()
    return raw_line


def load_inventory_names(path: str):
    raw_lines = []
    with open(path, 'r', encoding='utf-8', errors='replace') as handle:
        raw_lines = [line.rstrip('\n') for line in handle]

    inventory_names = []
    buffer = ''
    for line in raw_lines:
        if not line.strip():
            continue

        if buffer:
            candidate = buffer + ' ' + line.strip()
            if '\t' in line or re.search(r' {2,}', line) or re.search(r'\d+\.?\d*', line):
                inventory_names.append(extract_inventory_name(candidate))
                buffer = ''
            else:
                inventory_names.append(buffer)
                buffer = line.strip()
            continue

        if '\t' in line or re.search(r' {2,}', line):
            inventory_names.append(extract_inventory_name(line))
        else:
            inventory_names.append(line.strip())

    if buffer:
        inventory_names.append(extract_inventory_name(buffer))

    return [name for name in inventory_names if name]


def build_db_name_map():
    app = create_app()
    with app.app_context():
        db_names = [medicine.name for medicine in Medicine.query.all()]
    normalized_db = {}
    for original in db_names:
        normalized = normalize_name(original)
        if normalized not in normalized_db:
            normalized_db[normalized] = []
        normalized_db[normalized].append(original)
    return normalized_db


def insert_missing_medicines(missing_names):
    app = create_app()
    inserted_count = 0
    with app.app_context():
        for name in missing_names:
            trimmed_name = name.strip()
            if not trimmed_name:
                continue
            trimmed_name = trimmed_name[:150]
            medicine = Medicine(
                name=trimmed_name,
                description='',
                price=0.0,
                stock=0,
                category='Imported',
                image_url='',
                requires_prescription=False,
            )
            db.session.add(medicine)
            inserted_count += 1
        db.session.commit()
    return inserted_count


def main() -> None:
    parser = argparse.ArgumentParser(description='Compare an inventory name list to the medicines database.')
    parser.add_argument('input_file', help='Path to the inventory text file.')
    parser.add_argument('--missing-output', default='missing_inventory_names.txt', help='Write missing inventory names to this file.')
    parser.add_argument('--unique', action='store_true', help='Compare only unique inventory names.')
    parser.add_argument('--insert-missing', action='store_true', help='Insert missing inventory names into the medicines database.')
    args = parser.parse_args()

    inventory_names = load_inventory_names(args.input_file)
    if args.unique:
        normalized_seen = set()
        unique_names = []
        for name in inventory_names:
            normalized = normalize_name(name)
            if normalized and normalized not in normalized_seen:
                normalized_seen.add(normalized)
                unique_names.append(name)
        inventory_names = unique_names

    db_name_map = build_db_name_map()

    matched = []
    missing = []
    for name in inventory_names:
        normalized = normalize_name(name)
        if normalized and normalized in db_name_map:
            matched.append((name, db_name_map[normalized]))
        else:
            missing.append(name)

    print(f'Total inventory lines: {len(inventory_names)}')
    print(f'Unique DB names: {len(db_name_map)}')
    print(f'Matched inventory names: {len(matched)}')
    print(f'Missing inventory names: {len(missing)}')

    if missing:
        with open(args.missing_output, 'w', encoding='utf-8') as handle:
            handle.write('\n'.join(missing))
        print(f'Missing names written to: {args.missing_output}')

    if matched:
        print('\nSample matches:')
        for inventory_name, db_matches in matched[:20]:
            print(f'  {inventory_name} -> {db_matches[:3]}')

    if args.insert_missing and missing:
        unique_missing = []
        missing_seen = set()
        for name in missing:
            normalized = normalize_name(name)
            if normalized and normalized not in missing_seen:
                missing_seen.add(normalized)
                unique_missing.append(name)

        insert_count = insert_missing_medicines(unique_missing)
        print(f'Inserted {insert_count} missing medicine records into the database.')


if __name__ == '__main__':
    main()
