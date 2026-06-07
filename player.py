from ui import print_header, print_divider, slow_print
from items import Consumable

class Player:
    def __init__(self, name, background):
        self.name = name
        self.background = background
        
        self.level = 1
        self.xp = 0
        self.xp_to_next_level = 100
        
        self.inventory = []
        self.equipped_weapon = None
        self.equipped_armor = None
        self.is_defending = False 
        
        # flagi do śledzenia większej ilości wyborów fabularnych
        self.event_alley_done = False
        self.event_street_done = False
        self.event_clinic_done = False
        self.event_station_done = False
    
        if background == "Uliczny Ronin":
            self.max_hp = 25
            self.attack = 5
            self.armor = 2
            self.speed = 7
            self.lore = "Wychowały cię brutalne ulice i gangi. Byłeś ich najlepszym wojownikiem. Wykonywałeś rozkazy bez pytania, aż do dnia, gdy kazali ci skrzywdzić niewinnych ludzi. Odmówiłeś. W nagrodę dostałeś kulę i wrzucono cię do śmieci. Przeżyłeś tylko dzięki chęci zemsty. Jesteś duchem, który wrócił, by zniszczyć korporację Eden od środka."
            self.appearance = "Jesteś wysoki i nosisz długi, zniszczony płaszcz. Twoja prawa ręka to w całości metalowa proteza, która cicho buczy przy każdym ruchu. Na metalu wyryto wzory przypominające smoki. W ustach zawsze trzymasz zapalone cygaro, żeby ukryć zapach brudnego miasta."
        
        elif background == "Były Egzekutor":
            self.max_hp = 40
            self.attack = 4
            self.armor = 4
            self.speed = 3
            self.lore = "Przez dziesięć lat byłeś żołnierzem Konsorcjum Eden. Ślepo wierzyłeś, że bronicie porządku. Zrozumiałeś swój błąd, gdy kazali ci zrzucić trujący gaz na dzielnicę biedoty. Próbowałeś to zgłosić, więc wydali na ciebie wyrok śmierci. Uciekłeś, ale zabrałeś ze sobą ich największe tajemnice."
            self.appearance = "Jesteś wielki i poruszasz się jak maszyna. Twoja skóra na karku i ramionach jest wzmocniona ukrytym pancerzem. Twoje lewe oko to sztuczna soczewka, która świeci w ciemności na czerwono. Ludzie na ulicy ze strachem schodzą ci z drogi."
        
        else: # Haker Podziemia
            self.max_hp = 30
            self.attack = 3
            self.armor = 3
            self.speed = 6
            self.lore = "Dla ciebie prawdziwy świat to komputery. Jesteś genialnym hakerem. Udało ci się włamać do najpilniej strzeżonych serwerów Edenu i ukraść potężnego wirusa. Niestety, systemy obronne korporacji zdążyły cię namierzyć i lekko uszkodzić twój układ nerwowy. Masz migreny, ale wciąż jesteś najgroźniejszym umysłem w mieście."
            self.appearance = "Jesteś bardzo blady, bo rzadko widujesz słońce, a pod oczami masz ciemne sińce. Z tyłu głowy wystają ci metalowe wejścia na kable. Nosisz rzucającą się w oczy, błyszczącą kurtkę i ciemne okulary, na których od wewnątrz wyświetlają ci się dane komputerowe."
            
        self.hp = self.max_hp

    def display_stats(self):
        print_header(f"TWOJE STATYSTYKI: {self.name} ({self.background})", color="cyan")
        
        print(f"Poziom: {self.level} | Doświadczenie: {self.xp}/{self.xp_to_next_level}")
        print(f"Zdrowie (HP): {self.hp}/{self.max_hp}")
        
        total_attack = self.attack + (self.equipped_weapon.bonus if self.equipped_weapon else 0)
        total_armor = self.armor + (self.equipped_armor.bonus if self.equipped_armor else 0)
        
        print(f"Siła Ataku: {total_attack} (Baza: {self.attack})")
        print(f"Pancerz: {total_armor} (Baza: {self.armor})")
        print(f"Szybkość Uniku: {self.speed}")
        
        weapon_name = self.equipped_weapon.name if self.equipped_weapon else "Brak (Gołe pięści)"
        armor_name = self.equipped_armor.name if self.equipped_armor else "Brak (Zwykłe ubranie)"
        
        print(f"\nUżywany sprzęt:")
        print(f"Broń: {weapon_name} | Pancerz: {armor_name}")
        
        if self.inventory:
            print("\nZawartość plecaka:")
            for item in self.inventory:
                print(f"- {item.name}")
        else:
            print("\nTwój plecak jest pusty.")
        print_divider(color="cyan")

    def use_item(self, item_name):
        for item in self.inventory:
            if item.name.lower() == item_name.lower() and isinstance(item, Consumable):
                healed = self.heal(item.heal_amount)
                self.inventory.remove(item)
                slow_print(f"Używasz: {item.name}. Odzyskujesz {healed} punktów zdrowia!", color="green")
                return True
        slow_print("Nie masz takiego przedmiotu leczącego w plecaku.", color="yellow")
        return False

    def heal(self, amount):
        missing_hp = self.max_hp - self.hp
        actual_heal = min(amount, missing_hp)
        self.hp += actual_heal
        return actual_heal

    def gain_xp(self, amount):
        self.xp += amount
        slow_print(f"[+] Zyskujesz {amount} punktów doświadczenia.", color="cyan", delay=0.01)
        if self.xp >= self.xp_to_next_level:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.xp -= self.xp_to_next_level
        self.xp_to_next_level = int(self.xp_to_next_level * 1.5) 
        
        self.max_hp += 5
        self.hp = self.max_hp
        self.attack += 1
        self.speed += 1
        
        print(f"\n*** AWANS: Osiągnąłeś poziom {self.level}! ***")
        print("Twoje zdrowie zostało w pełni odnowione, a siła wzrosła.\n")

    def take_damage(self, damage):
        total_armor = self.armor + (self.equipped_armor.bonus if self.equipped_armor else 0)
        
        if self.is_defending:
            total_armor += 3
            self.is_defending = False 
            
        actual_damage = max(1, damage - total_armor)
        self.hp -= actual_damage
        return actual_damage