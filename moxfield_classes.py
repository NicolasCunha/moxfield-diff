# moxfield_card_csv.py
# Wrapper class for Moxfield CSV card representation
class MoxfieldCardCsv:

    def __init__(self, count, tradelist_count, name, edition, condition, language, foil, tags, last_modified, collector_number, alter, proxy, purchase_price):
        self.count = count
        self.tradelist_count = tradelist_count
        self.name = name
        self.edition = edition
        self.condition = condition
        self.language = language
        self.foil = foil
        self.tags = tags
        self.last_modified = last_modified
        self.collector_number = collector_number
        self.alter = alter
        self.proxy = proxy
        self.purchase_price = purchase_price

class MoxfieldCardTxt:

    def __init__(self, count, name, edition, collector_number):
        self.count = count
        self.name = name
        self.edition = edition
        self.collector_number = collector_number