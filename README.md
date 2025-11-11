# moxfield-csv-diff

Simple tool to diff two CSV exports from [Moxfield](https://moxfield.com/) decklists/collections.

This is useful to identify cards that you don't have in your collection compared to a decklist, but can be used for any two Moxfield CSV exports.

The diff is done using the following fields:

- Name
- Edition
- Collector Number

Any other fields are ignored for the purpose of the diff.
For example, if you have the same card in different quantities, the card will not appear in the diff.

The template used by Moxfield's CSV is:

```
"Count","Tradelist Count","Name","Edition","Condition","Language","Foil","Tags","Last Modified","Collector Number","Alter","Proxy","Purchase Price"
"1","1","Ancient Ziggurat","plst","Near Mint","English","","","2025-11-10 00:02:54.783000","CON-141","False","False",""
```

## Usage

Compares cards in TXT format that are missing from a CSV file.

```bash
python3 moxfield_csv_diff.py collection.csv decklist.txt csv-txt
```

Compares cards in CSV format that are missing from another CSV file.

```bash
python3 moxfield_csv_diff.py collection.csv another_collection.csv csv-csv
```

This will generate both a CSV file in Moxfield format and a TXT file following [MTG Print](https://mtgprint.net/) format, which is similar to MTGO.