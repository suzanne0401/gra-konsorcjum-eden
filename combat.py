import time
from utils import roll_dice
from ui import print_header, print_divider, slow_print, pause
from items import Consumable # Dodajemy import przedmiotów leczących

def start_combat(player, enemy):
    print_header(f"ZAGROŻENIE WYKRYTE: {enemy.name}", color=enemy.color)
    slow_print(f"Bojowe systemy ostrzegawcze wyją. {enemy.name} rusza do ataku!", color="red")
    time.sleep(0.5)
    
    if player.speed >= enemy.speed:
        slow_print(f">>> Twoje ruchy są szybsze! Masz inicjatywę!", color="green")
        player_turn = True
    else:
        slow_print(f">>> {enemy.name} uderza z zaskoczenia! Brak czasu na reakcję!", color="red")
        player_turn = False
        
    time.sleep(0.5)

    while player.hp > 0 and enemy.is_alive():
        print_divider(color=enemy.color)
        
        if player_turn:
            print(f"--- TWOJA TURA --- [Integralność: {player.hp}/{player.max_hp} HP]")
            print("[1] Atak bezpośredni")
            print("[2] Pozycja defensywna (Zwiększa pancerz przed następnym ciosem)")
            print("[3] Użyj przedmiotu leczącego")
            
            action = input("Wybierz akcję (1/2/3) > ").strip()
            
            # --- OBRONA ---
            if action == '2':
                player.is_defending = True
                slow_print("Przechodzisz w tryb obronny. Twoje serwomotory napinają się, gotowe przyjąć cios.", color="cyan")
                player_turn = False
                continue
                
            # --- LECZENIE ---
            elif action == '3':
                # Szukamy tylko przedmiotów, które są typu Consumable
                consumables = [item for item in player.inventory if isinstance(item, Consumable)]
                if not consumables:
                    slow_print("Brak leków w ekwipunku! Wybierz inną akcję.", color="yellow")
                    continue # Gracz nie traci tury, może wybrać znowu
                else:
                    print("Dostępne wsparcie medyczne:")
                    for i, c in enumerate(consumables):
                        print(f"{i+1}. {c.name} (+{c.heal_amount} HP)")
                    
                    choice = input("Wybierz numer leku (lub wciśnij Enter, by anulować) > ")
                    try:
                        idx = int(choice) - 1
                        if 0 <= idx < len(consumables):
                            # Używamy przedmiotu za pomocą funkcji gracza
                            player.use_item(consumables[idx].name)
                            player_turn = False
                            continue
                    except ValueError:
                        print("Anulowano leczenie.")
                        continue # Gracz wraca do wyboru akcji
                        
            #ATAK
            weapon_bonus = player.equipped_weapon.bonus if player.equipped_weapon else 0
            base_atk = player.attack + weapon_bonus
            roll = roll_dice(1, 6)
            total_attack = base_atk + roll
            
            slow_print(f"Inicjujesz sekwencję uderzeniową! (Rzut: {roll}, Siła: {total_attack})", color="cyan")
            
            dmg_dealt = enemy.take_damage(total_attack)
            slow_print(f"TRAFIENIE! Zadajesz {dmg_dealt} obrażeń! {enemy.name} traci stabilność ({max(0, enemy.hp)}/{enemy.max_hp} HP).", color="green")
            
            player_turn = False
            
        else:
            print("--- TURA PRZECIWNIKA ---")
            time.sleep(0.5)
            
            slow_print(f"{enemy.name} przypuszcza brutalny szturm...", color=enemy.color)
            
            roll = roll_dice(1, 6)
            total_attack = enemy.attack + roll
            
            slow_print(f"Atak przełamuje powietrze! (Rzut: {roll}, Siła wroga: {total_attack})", color=enemy.color)
            
            dmg_received = player.take_damage(total_attack)
            
            #blok
            if dmg_received <= 1 and player.is_defending:
                slow_print(f"BLOK! Twoja pozycja defensywna pochłania siłę uderzenia. Otrzymujesz tylko {dmg_received} obrażeń. Zostaje Ci {max(0, player.hp)}/{player.max_hp} HP.", color="green")
            else:
                slow_print(f"USZKODZENIA! Otrzymujesz {dmg_received} obrażeń! Zostaje Ci {max(0, player.hp)}/{player.max_hp} HP.", color="red")
            
            player_turn = True
            
        time.sleep(0.5)

    print_divider()
    if player.hp <= 0:
        slow_print("[!] Twoje systemy podtrzymywania życia gasną. Konsorcjum Eden pochłania kolejną duszę.", color="red")
        return False  
    else:
        slow_print(f"[!] Sygnał wroga zanikł. {enemy.name} został zneutralizowany.", color="green")
        player.gain_xp(enemy.xp_reward)
        pause()
        return True