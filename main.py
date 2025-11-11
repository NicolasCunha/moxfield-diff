import shutil
import os
import sys
from moxfield_classes import MoxfieldCardCsv
from utils import remove_letters
from parsers import parse_csv_file_to_cards, parse_moxfield_txt_file_to_cards
from exporters import export_to_csv_cards_to_moxfield_csv, export_to_csv_cards_to_txt
from diffs import diff_cards_from_csv_lists, diff_csv_txt

# Main function
def main():

    # Check if there is a file argument
    if not sys.argv or len(sys.argv) < 4:
        print("Not enough arguments. Inform both file paths and comparison types (csv-csv, csv-txt")
        return

    file1 = sys.argv[1]
    file2 = sys.argv[2]
    format_comparison = sys.argv[3]  # 'csv-csv' or 'csv-txt'

    # Check if both files exists
    if not os.path.isfile(file1) or not os.path.isfile(file2):
        print("One or both of the specified files do not exist.")
        return
    
    # Check if both files are not the same
    if os.path.abspath(file1) == os.path.abspath(file2):
        print("Both file paths point to the same file. Please provide different files.")
        return
    
    # Check if both files are not empty
    if os.path.getsize(file1) == 0 or os.path.getsize(file2) == 0:
        print("One or both of the specified files are empty.")
        return
    
    # Chek if both files are readable
    if not os.access(file1, os.R_OK) or not os.access(file2, os.R_OK):
        print("One or both of the specified files are not readable.")
        return
    
    shutil.rmtree("output")
    os.mkdir("output")
    
    if format_comparison == 'csv-txt':
        # If first file is CSV and second is TXT, parse them and find differences
        missing_cards = diff_csv_txt(file1, file2)
        # Print how many cards are missing
        print(f"Cards in '{file2}' missing from '{file1}': {len(missing_cards)}")
        # Cast missing_cards to MoxfieldCardCsv for export
        missing_cards_csv = []
        for card in missing_cards:
            missing_cards_csv.append(MoxfieldCardCsv(
                count=card.count,
                tradelist_count='0',
                name=card.name,
                edition=card.edition.upper(),
                condition='',
                language='',
                foil='',
                tags='',
                last_modified='',
                collector_number=card.collector_number,
                alter='',
                proxy='',
                purchase_price=''
            ))
        # Export missing cards to a new CSV file using moxfield format
        export_to_csv_cards_to_moxfield_csv(missing_cards_csv, "./output/missing_cards.csv")
        # Export missing cards to a simple text file using MTG Print format
        export_to_csv_cards_to_txt(missing_cards_csv, "./output/missing_cards.txt")
        # Export cards from file2 that exists in file1 to a new CSV file using moxfield format
        existing_cards = []
        for card in parse_moxfield_txt_file_to_cards(file2):
            found = False
            for missing_card in missing_cards:
                if (card.name == missing_card.name and
                    card.edition.upper() == missing_card.edition.upper() and
                    remove_letters(card.collector_number) == remove_letters(missing_card.collector_number)):
                    found = True
                    break
            if not found:
                existing_cards.append(MoxfieldCardCsv(
                    count=card.count,
                    tradelist_count='0',
                    name=card.name,
                    edition=card.edition.upper(),
                    condition='',
                    language='',
                    foil='',
                    tags='',
                    last_modified='',
                    collector_number=card.collector_number,
                    alter='',
                    proxy='',
                    purchase_price=''
                ))
        export_to_csv_cards_to_moxfield_csv(existing_cards, "./output/existing_cards.csv")
        # Export cards that exists in both files to a simple text file using MTG Print format
        export_to_csv_cards_to_txt(existing_cards, "./output/existing_cards.txt")
        return
    
    if format_comparison == 'csv-csv':
        # If both files are CSVs, parse them and find differences
        csv_cards_in_file1 = parse_csv_file_to_cards(file1)
        csv_cards_in_file2 = parse_csv_file_to_cards(file2)
        # Find cards from file2 that are not in file1, considering only name, edition and collector number
        missing_cards = diff_cards_from_csv_lists(csv_cards_in_file1, csv_cards_in_file2)
        # Print how many cards are missing
        print(f"Cards in '{file2}' missing from '{file1}': {len(missing_cards)}")
        # Export missing cards to a new CSV file using moxfield format
        export_to_csv_cards_to_moxfield_csv(missing_cards, "./output/missing_cards.csv")
        # Export missing cards to a simple text file using MTG Print format
        export_to_csv_cards_to_txt(missing_cards, "./output/missing_cards.txt")
        # Export cards from file2 that exists in file1 to a new CSV file using moxfield format
        existing_cards = []
        for card in csv_cards_in_file2:
            found = False
            for missing_card in missing_cards:
                if (card.name == missing_card.name and
                    card.edition == missing_card.edition and
                    remove_letters(card.collector_number) == remove_letters(missing_card.collector_number)):
                    found = True
                    break
            if not found:
                existing_cards.append(card)
        export_to_csv_cards_to_moxfield_csv(existing_cards, "./output/existing_cards.csv")
        # Export cards that exists in both files to a simple text file using MTG Print format
        export_to_csv_cards_to_txt(existing_cards, "./output/existing_cards.txt")
        return


# Run the main function
if __name__ == "__main__":
    main()