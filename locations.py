from ui import print_header, print_divider, slow_print, print_text

class Location:
    def __init__(self, name, first_visit_desc, short_desc, color="white"):
        self.name = name
        self.first_visit_desc = first_visit_desc
        self.short_desc = short_desc
        self.color = color
        self.visited = False
        self.paths = {} 
        self.enemy = None
        self.item = None

    def add_path(self, command, location):
        self.paths[command] = location

    def set_enemy(self, enemy):
        self.enemy = enemy

    def set_item(self, item):
        self.item = item

    def look_around(self):
        print_header(f"SEKTOR: {self.name.upper()}", color=self.color)
        
        if not self.visited:
            slow_print(self.first_visit_desc, color=self.color, delay=0.04)
            self.visited = True
        else:
            slow_print(self.short_desc, color=self.color, delay=0.03)
            
        print_divider(color=self.color)
            
        if self.item:
            slow_print(f"[HUD] Skaner taktyczny wykrył obiekt: {self.item.name}.", color="green")
            
        # Zmienione na kolorowe wyświetlanie!
        print_text("\nDOSTĘPNE KOMENDY / ŚCIEŻKI:", color=self.color)
        if not self.paths:
            print_text("- Brak widocznych dróg wyjścia.", color=self.color)
        else:
            for command in self.paths.keys():
                print_text(f"- {command}", color=self.color)