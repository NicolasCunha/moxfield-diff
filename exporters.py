# Function to export a list of MoxfieldCardCsv objects to a CSV file
import csv
from utils import remove_letters


def export_to_csv_cards_to_moxfield_csv(cards, output_file):
    with open(output_file, mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Count', 'Tradelist Count', 'Name', 'Edition', 'Condition', 'Language', 'Foil', 'Tags', 'Last Modified', 'Collector Number', 'Alter', 'Proxy', 'Purchase Price']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        for card in cards:
            writer.writerow({
                'Count': card.count,
                'Tradelist Count': card.tradelist_count,
                'Name': card.name,
                'Edition': card.edition.upper(),
                'Condition': card.condition,
                'Language': card.language,
                'Foil': card.foil,
                'Tags': card.tags,
                'Last Modified': card.last_modified,
                'Collector Number': card.collector_number,
                'Alter': card.alter,
                'Proxy': card.proxy,
                'Purchase Price': card.purchase_price
            })

# Function to export a list of MoxfieldCardCsv objects to a text file in TXT format
def export_to_csv_cards_to_txt(cards, output_file):
    with open(output_file, mode='w') as txtfile:
        for card in cards:
            line = f"{card.count}x {card.name} ({card.edition}) {remove_letters(card.collector_number)}\n"
            txtfile.write(line)
