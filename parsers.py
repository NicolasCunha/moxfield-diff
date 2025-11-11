import csv
import re
from moxfield_classes import MoxfieldCardCsv, MoxfieldCardTxt

# Function to parse a CSV file and return a list of MoxfieldCardCsv objects
def parse_csv_file_to_cards(csv_file_path):
    cards = []
    with open(csv_file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            card = MoxfieldCardCsv(
                count=row['Count'],
                tradelist_count=row['Tradelist Count'],
                name=row['Name'],
                edition=row['Edition'].upper(),
                condition=row['Condition'],
                language=row['Language'],
                foil=row['Foil'],
                tags=row['Tags'],
                last_modified=row['Last Modified'],
                collector_number=row['Collector Number'],
                alter=row['Alter'],
                proxy=row['Proxy'],
                purchase_price=row['Purchase Price']
            )
            cards.append(card)
    return cards

# Function to parse a Moxfield TXT file and return a list of MoxfieldCardTxt objects
def parse_moxfield_txt_file_to_cards(txt_file_path):
    cards = []
    with open(txt_file_path, 'r') as txtfile:
        for line in txtfile:
            # Example line: 1 The First Sliver (PRM) 91325
            match = re.match(r'(\d+)x?\s+(.+?)\s+\((.+?)\)\s+([^\s]+)', line)
            if match:
                count = match.group(1)
                name = match.group(2)
                edition = match.group(3).upper()
                collector_number = match.group(4)
                card = MoxfieldCardTxt(count, name, edition, collector_number)
                cards.append(card)
    return cards