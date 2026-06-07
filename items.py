class Item:
    """klasa bazowa dla wszystkich przedmiotów"""
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def __str__(self):
        return f"{self.name} - {self.description}"

class Weapon(Item):
    """zwiększa siłę ataku gracza"""
    def __init__(self, name, description, bonus):
        super().__init__(name, description)
        self.bonus = bonus

    def __str__(self):
        return f"[BROŃ] {self.name} (+{self.bonus} Atak) - {self.description}"

class Armor(Item):
    """zwiększa obronę gracza"""
    def __init__(self, name, description, bonus):
        super().__init__(name, description)
        self.bonus = bonus

    def __str__(self):
        return f"[PANCERZ] {self.name} (+{self.bonus} Pancerz) - {self.description}"

class Consumable(Item):
    """nowa klasa: przedmioty leczące, które można zużyć"""
    def __init__(self, name, description, heal_amount):
        super().__init__(name, description)
        self.heal_amount = heal_amount

    def __str__(self):
        return f"[LEKARSTWO] {self.name} (+{self.heal_amount} HP) - {self.description}"

class KeyItem(Item):
    """przedmiot fabularny do odblokowania ukrytych ścieżek"""
    def __init__(self, name, description):
        super().__init__(name, description)
        
    def __str__(self):
        return f"[KLUCZOWY] {self.name} - {self.description}"