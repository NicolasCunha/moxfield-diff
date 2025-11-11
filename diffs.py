from parsers import parse_csv_file_to_cards, parse_moxfield_txt_file_to_cards
from utils import remove_letters

# Function to find cards in file2 that are not in file1
def diff_cards_from_csv_lists(csv_cards_in_file1, csv_cards_in_file2):
    missing_cards = []
    for card2 in csv_cards_in_file2:
        found = False
        for card1 in csv_cards_in_file1:
            if (card1.name == card2.name and
                card1.edition == card2.edition and
                remove_letters(card1.collector_number) == remove_letters(card2.collector_number)):
                found = True
                break
        if not found:
            missing_cards.append(card2)
    return missing_cards

# Function to find txt cards in file2 that are not in csv file1
def diff_cards_from_csv_txt_lists(csv_cards_in_file, txt_cards_in_file):
    missing_cards = []
    for txt_card in txt_cards_in_file:
        found = False
        for csv_card in csv_cards_in_file:
            if (csv_card.name == txt_card.name and
                csv_card.edition.upper() == txt_card.edition.upper() and
                remove_letters(csv_card.collector_number) == remove_letters(txt_card.collector_number)):
                found = True
                break
        if not found:
            missing_cards.append(txt_card)
    return missing_cards

# Function to find cards in csv file2 that are not in csv file1
def diff_csv_csv(file1, file2):
    csv_cards_in_file1 = parse_csv_file_to_cards(file1)
    csv_cards_in_file2 = parse_csv_file_to_cards(file2)
    missing_cards = diff_cards_from_csv_lists(csv_cards_in_file1, csv_cards_in_file2)
    return missing_cards

# Function to find cards in csv file2 that are not in txt file1
def diff_csv_txt(file1, file2):
    csv_cards_in_file = parse_csv_file_to_cards(file1)
    print(  f'Parsed {len(csv_cards_in_file)} cards from CSV file {file1}'  )
    txt_cards_in_file = parse_moxfield_txt_file_to_cards(file2)
    print(  f'Parsed {len(txt_cards_in_file)} cards from TXT file {file2}'  )
    missing_cards = diff_cards_from_csv_txt_lists(csv_cards_in_file, txt_cards_in_file)
    return missing_cards