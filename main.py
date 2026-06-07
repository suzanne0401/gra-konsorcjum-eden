import sys
import time
from utils import clear_screen
from ui import print_header, print_divider, slow_print, print_text, pause
from player import Player
from items import Weapon, Armor, Consumable, KeyItem
from enemies import Bodyguard, PatrolLeader, FixerVIP, DirectorVIP
from combat import start_combat
from locations import Location

def play_cinematic_intro():
    clear_screen()
    print_header("K O N S O R C J U M   E D E N", color="cyan")
    slow_print("[WSKAZÓWKA]: Aby natychmiast wyświetlić tekst, naciśnij SPACJĘ.\nDo przechodzenia do kolejnych stron historii używaj klawisza ENTER.\n", color="yellow", delay=0.03)
    pause()
    
    clear_screen()
    print_header("PROLOG", color="cyan")
    part_1 = (
        "Rok 2111. Neo-Warszawa.\n\n"
        "Deszcz w tym mieście nigdy nie jest czysty. Zawsze smakuje rdzą i tanim paliwem. Kiedy patrzysz w górę, nie widzisz słońca ani gwiazd. Widzisz tylko setki wysokich, szklanych wieżowców, które świecą sztucznym światłem reklam. Na samej górze, w pięknych, sterylnych apartamentach, mieszkają szefowie korporacji. Na dole, w brudzie i smogu, zwykli ludzie walczą o przetrwanie każdego dnia."
    )
    slow_print(part_1, delay=0.04, color="gray")
    pause()
    
    clear_screen()
    print_header("PROLOG", color="cyan")
    part_2 = (
        "Konsorcjum Eden to dawno już coś więcej niż tylko firma. To oni rządzą światem. Kontrolują internet, produkują jedzenie, a nawet decydują o tym, kto ma prawo żyć. Jeśli nie masz pieniędzy, by opłacić abonament za czystą wodę lub powietrze, stajesz się ich własnością."
    )
    slow_print(part_2, delay=0.04, color="gray")
    pause()
    
    clear_screen()
    print_header("PROLOG", color="cyan")
    part_3 = (
        "Ale ty jesteś błędem w ich idealnym systemie.\n\n"
        "Zdobyleś właśnie coś, co może ich zniszczyć. W kieszeni ściskasz mały, metalowy dysk. Zapisano na nim potężnego wirusa komputerowego o nazwie Ouroboros. Jeśli wgrasz go do głównego systemu, skasujesz wszystkie długi biednych ludzi i zniszczysz bogactwo Konsorcjum Eden."
    )
    slow_print(part_3, delay=0.04, color="white")
    pause()
    
    clear_screen()
    print_header("PROLOG", color="cyan")
    part_4 = (
        "Oczywiście korporacja już wie, co ukradłeś. Wysłali za tobą swoich najlepszych morderców. Słyszysz w oddali wyjące syreny policyjne, które zbliżają się do twojej pozycji.\n\n"
        "Stoisz w ciemnym, brudnym zaułku. Aby zmienić świat, musisz przeżyć tę noc i dotrzeć na sam szczyt wieży nadawczej. Zaczynamy."
    )
    slow_print(part_4, delay=0.04, color="cyan")
    pause()

def create_character():
    clear_screen()
    print_header("TWORZENIE BOHATERA", color="cyan")
    
    print_text("Kim jesteś? Twoja przeszłość ukształtuje to, jak poradzisz sobie z trudnościami.\n", color="white")
    print_divider()
    print_text("1. ULICZNY RONIN", color="red")
    print_text("   Statystyki: [Atak: 5 | Pancerz: 2 | Szybkość: 7 | Zdrowie: 25]", color="gray")
    print_text("   Opis: Były wojownik gangu, zdradzony za dobre serce. Zwinny w walce z bliska.", color="gray")
    
    print_text("\n2. BYŁY EGZEKUTOR", color="blue")
    print_text("   Statystyki: [Atak: 4 | Pancerz: 4 | Szybkość: 3 | Zdrowie: 40]", color="gray")
    print_text("   Opis: Chodzący czołg, który uciekł z wojska korporacji. Wytrzymały, ale wolniejszy.", color="gray")
    
    print_text("\n3. HAKER PODZIEMIA", color="magenta")
    print_text("   Statystyki: [Atak: 3 | Pancerz: 3 | Szybkość: 6 | Zdrowie: 30]", color="gray")
    print_text("   Opis: Komputerowy geniusz. Delikatny, ale potrafi błyskawicznie unikać ciosów.", color="gray")
    print_divider()
    
    while True:
        choice = input("Wybierz postać (1, 2 lub 3) > ")
        if choice in ['1', '2', '3']:
            break
        print_text("Nieprawidłowy wybór. Wpisz cyfrę 1, 2 lub 3.", color="yellow")
        
    if choice == '1':
        background = "Uliczny Ronin"
    elif choice == '2':
        background = "Były Egzekutor"
    else:
        background = "Haker Podziemia"
        
    name = input("\nJak masz na imię? > ")
    return Player(name, background)

def play_character_intro(player):
    clear_screen()
    print_header(f"ZATWIERDZONO PROFIL: {player.name.upper()}", color="green")
    slow_print("TWOJA PRZESZŁOŚĆ:", color="cyan")
    slow_print(player.lore, color="white", delay=0.04)
    pause()
    
    clear_screen()
    print_header(f"ZATWIERDZONO PROFIL: {player.name.upper()}", color="green")
    slow_print("TWÓJ WYGLĄD:", color="cyan")
    slow_print(player.appearance, color="gray", delay=0.04)
    pause()
    
    clear_screen()
    print_header("POCZĄTEK", color="cyan")
    slow_print("Otwierasz oczy. Zimny deszcz spływa po twojej twarzy. Musisz ruszać.", color="yellow")
    pause()

def setup_world():
    loc_alley = Location(
        "Zaułek 404", 
        "Śmierdzi tu mokrymi śmieciami i starym olejem. Drony policyjne latają wysoko nad tobą, oświetlając ulice jasnymi promieniami. Jesteś bezpieczny w tym cieniu, ale nie możesz tu zostać na zawsze. W mroku obok kontenera dostrzegasz porzuconą, teleskopową pałkę. Przyda ci się.",
        "Stoisz w znajomym Zaułku 404. Cicho tu i spokojnie.",
        color="gray"
    )
    loc_street = Location(
        "Zalana Ulica", 
        "Wychodzisz na szeroką ulicę. Wszędzie stoją porzucone, zardzewiałe samochody. Neony na ścianach budynków mrugają na czerwono, rzucając upiorne światło na głębokie kałuże. Słyszysz czyjeś ciężkie kroki. Ktoś z bronią blokuje drogę na wprost.",
        "Zalana ulica. Tylko deszcz i czerwone światła neonów.",
        color="blue"
    )
    loc_clinic = Location(
        "Klinika Ripperdoca", 
        "Schodzisz do piwnicy pod sklepem. To nielegalna klinika medyczna. Ściany są odrapane, a na podłodze leżą zakrwawione bandaże i brudne strzykawki. Gdzieś w ciemności na zapleczu słyszysz ciche głosy. Możesz tu znaleźć coś, co uratuje ci życie w walce.",
        "Stara klinika. Nadal przyprawia o gęsią skórkę.",
        color="green"
    )
    loc_station = Location(
        "Główny Węzeł Sieciowy", 
        "To wielkie, bardzo zimne pomieszczenie pełne pracujących serwerów. Komputery cicho buczą, a wszystko wokół świeci na niebiesko. Jest tu strasznie pusto. Szybko orientujesz się, że Konsorcjum musiało wiedzieć, dokąd zmierzasz. Zastawili tu pułapkę.",
        "Pusta serwerownia. Chłód wdziera się pod ubranie.",
        color="yellow"
    )
    loc_club = Location(
        "Klub 'Czarny Lotos'", 
        "Udało ci się wejść od tyłu do bogatego klubu dla elity korporacyjnej. Niestety, wewnątrz jest pobojowisko. Drogie kanapy są rozerwane, a luksusowe drinki rozlane na podłodze. Pośrodku stoi samotny, elegancko ubrany mężczyzna. Uśmiecha się na twój widok i wyciąga broń.",
        "Klub nocny. Cicho tu jak w grobie.",
        color="magenta"
    )
    loc_roof = Location(
        "Dach - Wieża Nadawcza", 
        "Jesteś na samym szczycie wieżowca. Chmury są dosłownie na wyciągnięcie ręki, a wiatr mocno szarpie twoim ubraniem. Widzisz przed sobą główny komputer. Nagle ląduje przed tobą czarny helikopter, z którego wychodzi Dyrektor Operacyjny. Walka o losy świata właśnie się zaczyna.",
        "Dach. Miejsce, gdzie wszystko się skończy.",
        color="cyan"
    )

    pipe = Weapon("Teleskopowa Pałka", "Ciężka, metalowa pałka do samoobrony.", 3)
    jacket = Armor("Kevlarowy Płaszcz", "Wytrzymała kurtka. Chroni przed ciosami i kulami.", 3)
    medkit2 = Consumable("Stymulant Bojowy", "Mocny zastrzyk leczący nawet głębokie rany.", 20)
    vip_key = KeyItem("Karta Dostępu Level-10", "Złota karta Szefa Konsorcjum.")

    loc_alley.set_item(pipe)
    loc_station.set_item(vip_key)
    loc_club.set_item(medkit2)

    loc_street.set_enemy(Bodyguard())
    loc_station.set_enemy(PatrolLeader())
    loc_club.set_enemy(FixerVIP())
    loc_roof.set_enemy(DirectorVIP())

    loc_alley.add_path("idź na ulicę", loc_street)
    loc_street.add_path("idź do kliniki", loc_clinic)
    loc_street.add_path("idź do klubu", loc_club)
    loc_clinic.add_path("idź do węzła", loc_station)
    loc_club.add_path("idź do węzła", loc_station)
    loc_station.add_path("wjedź na dach", loc_roof)

    return loc_alley

def handle_story_events(player, location):
    event_played = False
    loc_color = location.color 
    
    if location.name == "Zaułek 404" and not player.event_alley_done:
        clear_screen()
        print_header("WYDARZENIE: DZIECKO ULICY", color=loc_color)
        slow_print("Zauważasz ruch w stercie śmieci. Spomiędzy worków wygląda brudny, wychudzony chłopiec. Ma może dziesięć lat. Z przerażeniem patrzy na policyjne drony na niebie. 'Panie... głodny jestem...' - mówi cicho. Zauważasz, że w ręku trzyma błyszczący naszyjnik, który pewnie komuś ukradł.", color="white")
        print_text("\n[1] Bądź bezlitosny. Odbierz mu naszyjnik (Zyskujesz doświadczenie, dziecko ucieka z płaczem).", color="gray")
        print_text("[2] Daj mu batonik energetyczny ze swojej kieszeni (Dziecko oddaje ci naszyjnik w podzięce).", color="gray")
        
        while True:
            wybor = input("\nCo robisz? (1/2) > ")
            if wybor in ['1', '2']: break
            print_text("Wybierz poprawną opcję (1 lub 2).", color="yellow")
            
        clear_screen()
        print_header("WYDARZENIE: DZIECKO ULICY", color=loc_color)
        if wybor == '1':
            slow_print("Wyrywasz mu błyskotkę z rąk. Chłopak ucieka w deszcz, płacząc. Świat jest brutalny, musisz dbać o siebie.", color="gray")
            player.gain_xp(40)
        else:
            slow_print("Dajesz mu jedzenie. Oczy dziecka błyszczą z radości. Wciska ci w dłoń naszyjnik i szybko znika w mroku. Czujesz, że postąpiłeś słusznie.", color="green")
            player.gain_xp(80) 
            
        player.event_alley_done = True
        pause()
        event_played = True

    elif location.name == "Zalana Ulica" and not player.event_street_done:
        clear_screen()
        print_header("WYDARZENIE: RANNY MĘŻCZYZNA", color=loc_color)
        slow_print("Pomiędzy spalonymi samochodami widzisz ciężko rannego mężczyznę w roboczym stroju. 'Korporacja... oni mi to zrobili...' - kaszle krwią. Widzisz, że ma przy pasie małą, pełną apteczkę ratunkową. Jeśli jej nie użyje na sobie w tej chwili, na pewno umrze.", color="white")
        print_text("\n[1] Pytasz go o tajemnice Konsorcjum (Zyskujesz wiedzę, ale mężczyzna umiera bez pomocy).", color="gray")
        print_text("[2] Kradniesz jego apteczkę dla siebie (Zyskujesz leczenie, on umiera, a ty czujesz wyrzuty sumienia).", color="gray")
        
        while True:
            wybor = input("\nCo robisz? (1/2) > ")
            if wybor in ['1', '2']: break
            print_text("Wybierz poprawną opcję (1 lub 2).", color="yellow")
            
        clear_screen()
        print_header("WYDARZENIE: RANNY MĘŻCZYZNA", color=loc_color)
        if wybor == '1':
            slow_print("Słuchasz jego ostatnich słów o pozycjach wrogów. Przekazuje ci cenne informacje, a potem zamyka oczy na zawsze.", color="yellow")
            player.gain_xp(60)
        else:
            slow_print("Zabierasz apteczkę. Mężczyzna patrzy na ciebie z niedowierzaniem i umiera. Przetrwanie wymaga trudnych decyzji.", color="gray")
            player.inventory.append(Consumable("Podstawowa Apteczka", "Skradziona rannemu na ulicy.", 20))
            slow_print("\n[!] OTRZYMANO PRZEDMIOT: Podstawowa Apteczka", color="green")
            slow_print("[i] WSKAZÓWKA: Od teraz możesz wpisać komendę 'ulecz', aby wyleczyć się poza walką.", color="cyan")
            
        player.event_street_done = True
        pause()
        event_played = True

    elif location.name == "Klinika Ripperdoca" and not player.event_clinic_done:
        clear_screen()
        print_header("WYDARZENIE: ZDESPEROWANY LEKARZ", color=loc_color)
        slow_print("Wchodzisz głębiej do kliniki. Nagle zza szafki wyskakuje starszy lekarz, celując do ciebie z małego pistoletu. 'Nie zbliżaj się! Płacę haracz Edenowi!' - krzyczy przerażony. Jego ręce mocno się trzęsą. Możesz go zastraszyć, żeby ci pomógł, albo spróbować go uspokoić.", color="white")
        print_text("\n[1] Zastrasz go. Przyłóż mu do głowy broń i każ zamontować darmowy pancerz (Wymuszasz darmowy sprzęt).", color="gray")
        print_text("[2] Opuść ręce. Powiedz, że walczysz z Konsorcjum i nie zrobisz mu krzywdy (Zyskujesz unikalny lek).", color="gray")
        
        while True:
            wybor = input("\nCo robisz? (1/2) > ")
            if wybor in ['1', '2']: break
            print_text("Wybierz poprawną opcję (1 lub 2).", color="yellow")
            
        clear_screen()
        print_header("WYDARZENIE: ZDESPEROWANY LEKARZ", color=loc_color)
        if wybor == '1':
            slow_print("Przygważdżasz go do ściany. Płaczący lekarz posłusznie zakłada na ciebie nową kurtkę wzmocnioną kevlarem.", color="yellow")
            player.inventory.append(Armor("Lekki Pancerz", "Zdobyty siłą w klinice.", 3))
            slow_print("\n[!] OTRZYMANO PRZEDMIOT: Lekki Pancerz", color="green")
        else:
            slow_print("Lekarz oddycha z ulgą. 'Walczysz z nimi? Jesteś szaleńcem... Weź to lekarstwo, przyda ci się.'", color="green")
            player.inventory.append(Consumable("Super-Lek", "Specjalna mikstura lekarza", 30))
            slow_print("\n[!] OTRZYMANO PRZEDMIOT: Super-Lek", color="green")
            
        player.event_clinic_done = True
        pause()
        event_played = True

    elif location.name == "Główny Węzeł Sieciowy" and not player.event_station_done:
        clear_screen()
        print_header("WYDARZENIE: ZAMKNIĘTY PRACOWNIK", color=loc_color)
        slow_print("Podchodzisz do wielkich serwerów. Nagle z jednego ze szklanych pokoi dobiega walenie w szybę. Uwięziony technik uderza w drzwi. Pokój powoli wypełnia się trującym gazem awaryjnym. Zamek w drzwiach chroni kod numeryczny. Możesz poświęcić czas by go zniszczyć, lub zignorować pracownika.", color="white")
        print_text("\n[1] Ignorujesz go. Nie masz czasu do stracenia, musisz biec dalej (Bezpieczna droga).", color="gray")
        print_text("[2] Tracisz czas, próbując rozbić drzwi i go uratować (Ryzykujesz zranieniem, ale możesz coś zyskać).", color="gray")
        
        while True:
            wybor = input("\nCo robisz? (1/2) > ")
            if wybor in ['1', '2']: break
            print_text("Wybierz poprawną opcję (1 lub 2).", color="yellow")
            
        clear_screen()
        print_header("WYDARZENIE: ZAMKNIĘTY PRACOWNIK", color=loc_color)
        if wybor == '1':
            slow_print("Odwracasz wzrok. Gaz wypełnia pokój. Technik upada na ziemię, a ty bezpiecznie ruszasz przed siebie.", color="gray")
        else:
            slow_print("Uderzasz z całej siły w szklane drzwi. Szkło pęka raniąc cię w ramię! Ale mężczyzna jest wolny. Wciska ci w dłoń zastrzyk przeciwbólowy.", color="green")
            player.hp -= 3 
            slow_print(f"Otrzymałeś 3 obrażenia. Zostało ci {player.hp} HP.", color="red")
            player.inventory.append(Consumable("Szybki Zastrzyk", "Zastrzyk przeciwbólowy z serwerowni", 15))
            slow_print("\n[!] OTRZYMANO PRZEDMIOT: Szybki Zastrzyk (użyj komendy 'ulecz')", color="green")
            
        player.event_station_done = True
        pause()
        event_played = True
        
    return event_played

def final_endings(player):
    clear_screen()
    print_header("F I N A Ł   -   KONSORCJUM EDEN", color="cyan")
    
    finale_text = (
        "Dyrektor Operacyjny pada na kolana, trzymając się za zranioną klatkę piersiową. 'Jesteś głupcem...' - mówi resztką sił. 'Eden to nie tylko firma... To my dajemy ludziom porządek...' Umiera na twoich oczach.\n\n"
        "Jego telefon zaczyna dzwonić. Podłączasz swój Dysk Ouroboros do wielkiego komputera na dachu. Na ekranie pojawiają się wszystkie pieniądze, konta i sekrety świata. Masz całkowitą kontrolę.\n\n"
        "Odbierasz telefon Dyrektora. Słyszysz spokojny głos Głównego Szefa Konsorcjum Eden.\n"
        "'Pokonałeś mojego najlepszego człowieka. Imponujące. Proponuję ci układ: nie psuj systemu. W zamian dam ci mnóstwo pieniędzy i luksusowe życie na szczycie obok mnie. Wybieraj.'"
    )
    slow_print(finale_text, delay=0.04, color="white")
    
    print_text("\n[1] ZGADZAM SIĘ (Dołączasz do złej korporacji za pieniądze).", color="gray")
    print_text("[2] NIE MA MOWY (Wpuszczasz wirusa i niszczysz system).", color="gray")
    
    has_vip_key = any(isinstance(item, KeyItem) and item.name == "Karta Dostępu Level-10" for item in player.inventory)
    if has_vip_key:
        print_text("[3] JESTEM NOWYM SZEFEM [Posiadasz Złotą Kartę] (Przejmujesz wszystkie pieniądze korporacji).", color="magenta")
        
    while True:
        choice = input("\nCo decydujesz na początek? (1/2/3) > ")
        if choice in ['1', '2'] or (choice == '3' and has_vip_key):
            break
        print_text("Błędny wybór. Wybierz dostępną opcję.", color="yellow")
        
    clear_screen()
    print_header("OSTATECZNA DECYZJA", color="cyan")
    
    if choice == '1':
        slow_print("Odłączasz dysk od komputera. 'Świetny wybór' - mówi Szef z zadowoleniem. 'Właśnie leci po ciebie mój prywatny helikopter. Ale żeby do nas dołączyć, musisz udowodnić całkowitą lojalność. Wypij płyn z fiolki, którą znajdziesz w płaszczu Dyrektora. Wymaże on twoje dotychczasowe wspomnienia. Zaczniesz nowe, bogate życie jako ktoś zupełnie inny.'\n", color="yellow")
        print_text("[A] Zgadzam się. Piję płyn. (Tracisz siebie, ale zyskujesz bogactwo).", color="gray")
        print_text("[B] To podstęp! Strzelam do nadlatującego helikoptera! (Walka do samego końca).", color="gray")
        
        while True:
            sub_choice = input("\nCo robisz? (A/B) > ").upper()
            if sub_choice in ['A', 'B']: break
            
        clear_screen()
        print_header("EPILOG", color="cyan")
        if sub_choice == 'A':
            epilog = (
                "Bierzesz głęboki oddech i wypijasz gęsty, syntetyczny płyn. Smakuje jak gorzkie wiśnie. Twoje oczy natychmiast robią się ciężkie, a wspomnienia dzisiejszej nocy rozmywają się jak łzy w deszczu.\n\n"
                "Budzisz się w jedwabnej pościeli. Prawdziwe, nieprzefiltrowane słońce wpada przez ogromne okno na setnym piętrze wieżowca. Spoglądasz w lustro i widzisz kogoś obcego w drogim garniturze. Ludzie nazywają cię Wiceprezesem. Masz wszystko: kredyty, władzę i bezpieczeństwo.\n\n"
                "Ale nocami, gdy patrzysz w dół na mieniące się światłami, brudne ulice Neo-Warszawy, czujesz dziwną, bardzo bolesną pustkę. Zwyciężyłeś w tej grze. Ale człowiek, który zaczął tę walkę, na zawsze przestał istnieć."
            )
            slow_print(epilog, color="yellow")
            print_text("\nK O N I E C", color="white")
        else:
            epilog = (
                "Zamiast wypić truciznę, wyciągasz broń. Gwardia Prezesa w helikopterze zupełnie nie spodziewała się takiego oporu. Twój celny strzał rozbija szybę kokpitu, a maszyna z głośnym hukiem wbija się w krawędź dachu! Płomienie oświetlają mrok nocy.\n\n"
                "Rzucasz się do ucieczki przez zrujnowane schody ewakuacyjne. Kule świszczą ci nad głową, a alarmy wyją w całym budynku. Adrenalina tłumi ból zmęczenia.\n\n"
                "Jesteś ścigany. Jesteś wrogiem publicznym numer jeden, wykrwawiającym się w brudnych zaułkach Neo-Warszawy. Straciłeś szansę na bogactwo i spokojne życie. Ale gdy opierasz się o zimny mur w Zaułku 404 i patrzysz w niebo, wiesz jedno: nikt nie jest twoim panem. Jesteś prawdziwie wolny."
            )
            slow_print(epilog, color="red")
            print_text("\nK O N I E C", color="white")

    elif choice == '2':
        slow_print("Wciskasz ENTER. Wirus Ouroboros uderza w sieć z niszczycielską siłą. Z ekranu znikają długi miliardów ludzi. Nagle wielki komputer zaczyna wyć: 'UWAGA. ATAK Z KOSMOSU. LASER ORBITALNY WYCELOWANY W WIEŻĘ NADAWCZĄ'.\n\nSzef Edenu wolał zniszczyć cały budynek z tobą w środku, niż stracić władzę nad światem. Masz tylko 10 sekund!\n", color="red")
        print_text("[A] Skaczę do szybu windy, żeby uciec na dół! (Bezpieczna ucieczka).", color="gray")
        print_text("[B] Zostaję przy komputerze! Zmieniam cel lasera na dom Szefa Konsorcjum! (Ogromne ryzyko).", color="gray")
        
        while True:
            sub_choice = input("\nCo robisz? (A/B) > ").upper()
            if sub_choice in ['A', 'B']: break
            
        clear_screen()
        print_header("EPILOG", color="cyan")
        if sub_choice == 'A':
            epilog = (
                "Rozbiegasz się i skaczesz w ciemność szybu windy sekundy przed tym, jak z nieba uderza oślepiający, biały promień. Huk rozrywa bębenki w uszach. Wieża nadawcza, symbol potęgi Edenu, po prostu wyparowuje nad twoją głową.\n\n"
                "Spadasz na splątane liny i kable, raniąc dłonie do krwi, ale przeżywasz. W tym samym czasie wirus Ouroboros kończy swoje dzieło. Ekrany w całym mieście gasną. Wychodzisz z gruzów na ulice.\n\n"
                "Ludzie wychodzą ze swoich nor. Nie ma już policji korporacyjnej, nie ma długów. Czeka was głód, walka o przetrwanie i ogromny chaos, ale po raz pierwszy od stulecia... przyszłość tego miasta należy do was."
            )
            slow_print(epilog, color="green")
            print_text("\nK O N I E C", color="white")
        else:
            epilog = (
                "Ignorujesz syreny alarmowe. Twoje zakrwawione palce latają po klawiaturze. Przekierowujesz satelitę bojowego. Komunikat 'Odmowa dostępu' ostatecznie zmienia się w 'Nowy cel namierzony'.\n\n"
                "Z okna na dachu widzisz, jak potężny laser z kosmosu uderza prosto w Zamek Prezesa na drugim końcu miasta. Pół dzielnicy korporacyjnej zamienia się w płynne, gorące szkło. Ale wieża, na której stoisz, również nie wytrzymuje fali uderzeniowej potężnego wybuchu i zaczyna się walić.\n\n"
                "Uśmiechasz się, patrząc jak ten zepsuty świat płonie na twoich oczach. Umierasz pod gruzami, ale wiesz, że twoje imię stanie się mitem. Legendą o duchu, który samotnie obalił boga i zniszczył Konsorcjum Eden."
            )
            slow_print(epilog, color="magenta")
            print_text("\nK O N I E C", color="white")

    elif choice == '3' and has_vip_key:
        slow_print("Wsuwasz Złotą Kartę do czytnika. System natychmiast wita cię jako Nowego Głównego Udziałowca. Jedną komendą odcinasz staremu Szefowi dostęp do wszystkich pieniędzy. Przejąłeś absolutną kontrolę nad wojskiem i miastem.\n\nSztuczna Inteligencja komputera pyta cię cicho: 'Nowy Szefie, co mam zrobić z ludźmi z niższych dzielnic?'\n", color="cyan")
        print_text("[A] Niech pracują dla mnie. Nie zmieniam niczego. (Zostajesz nowym, złym tyranem).", color="gray")
        print_text("[B] Rozdaj im pieniądze korporacji i otwórz bramy miasta! (Zostajesz dobrym zbawcą).", color="gray")
        
        while True:
            sub_choice = input("\nCo robisz? (A/B) > ").upper()
            if sub_choice in ['A', 'B']: break
            
        clear_screen()
        print_header("EPILOG", color="cyan")
        if sub_choice == 'A':
            epilog = (
                "Akceptujesz najwyższe uprawnienia. Systemy obronne miasta teraz słuchają tylko i wyłącznie ciebie. Patrzysz przez ogromną szybę na Neo-Warszawę. Wydajesz swój pierwszy rozkaz.\n\n"
                "'Zoptymalizować populację.'\n\n"
                "Policyjne drony, które jeszcze godzinę temu cię ścigały, teraz lecą w stronę najbiedniejszych sektorów, by zaprowadzić twój nowy porządek. Słyszysz w oddali eksplozje, ale w twoim wielkim biurze gra cicha, klasyczna muzyka. Usunąłeś starego szefa tylko po to, by zająć jego miejsce. Stałeś się potworem, bezwzględnym dyktatorem. Konsorcjum Eden przetrwało... zmienił się tylko jego właściciel."
            )
            slow_print(epilog, color="cyan")
            print_text("\nK O N I E C", color="white")
        else:
            epilog = (
                "Uruchamiasz natychmiastowy transfer gotówki. Na twoich oczach biliony kredytów z prywatnych kont Zarządu przepływają prosto na konta najbiedniejszych obywateli.\n\n"
                "Automatyczne, żelazne bramy odgradzające bogate sektory otwierają się z potężnym hukiem. Drony policyjne otrzymują rozkaz zrzucania zapasów jedzenia i leków na ulice. Przerażony głos byłego Prezesa w twojej słuchawce milknie na zawsze.\n\n"
                "Ulice pod tobą dosłownie eksplodują radością, a ty stoisz na dachu, odpalając cygaro. Zniszczyłeś ten chciwy świat za pomocą jego własnych narzędzi. Jesteś nowym, szalonym bogiem anarchii i zbawcą, jakiego to miasto od zawsze potrzebowało."
            )
            slow_print(epilog, color="magenta")
            print_text("\nK O N I E C", color="white")
    
    print_divider(color="cyan")
    slow_print("DZIĘKUJĘ ZA GRĘ! PRZESZEDŁEŚ 'KONSORCJUM EDEN'.", color="green", delay=0.05)
    pause() 
    sys.exit()

def main():
    play_cinematic_intro()
    
    player = create_character()
    play_character_intro(player)
    
    current_location = setup_world()
    
    clear_screen()
    print_header(f"BĄDŹ OSTROŻNY, {player.name}...", color="cyan")
    pause()

    while True:
        clear_screen()
        
        current_location.look_around()
        
        if current_location.enemy and current_location.enemy.is_alive():
            slow_print("\n[!!!] UWAGA! Wykryto przeciwnika! Zaczyna się walka!", color="red")
            pause()
            clear_screen()
            
            survived = start_combat(player, current_location.enemy)
            
            if not survived:
                sys.exit() 
                
            if current_location.name == "Dach - Wieża Nadawcza":
                final_endings(player)
                
            continue 
            
        event_triggered = handle_story_events(player, current_location)
        if event_triggered:
            continue 

        print_text("\nCo chcesz zrobić? (np. 'idź do...', 'podnieś', 'ulecz', 'statystyki')", color="white")
        command = input("> ").lower().strip()
        
        if command == "statystyki":
            clear_screen()
            player.display_stats()
            pause()
            
        elif command == "ulecz" or command == "uzyj":
            consumables = [item for item in player.inventory if isinstance(item, Consumable)]
            if consumables:
                clear_screen()
                print_header("APTECZKA", color="green")
                print_text(f"Masz aktualnie {player.hp} na {player.max_hp} punktów zdrowia.\n", color="white")
                for idx, c in enumerate(consumables):
                    print_text(f"[{idx+1}] {c.name} (Leczy: {c.heal_amount} zdrowia)", color="green")
                
                print_text("\nWpisz numer leku, którego chcesz użyć (lub wciśnij Enter, by zrezygnować)", color="white")
                wybor = input("> ")
                try:
                    idx = int(wybor) - 1
                    if 0 <= idx < len(consumables):
                        player.use_item(consumables[idx].name)
                    else:
                        print_text("Anulowano leczenie.", color="gray")
                except ValueError:
                    print_text("Anulowano leczenie.", color="gray")
            else:
                slow_print("[!] Nie masz aktualnie żadnych leków w plecaku.", color="yellow")
            pause()
                
        elif command == "podnieś":
            item = current_location.item
            if item:
                slow_print(f"\n[+] Zabierasz przedmiot: {item.name}.", color="green")
                player.inventory.append(item)
                
                if isinstance(item, Weapon):
                    player.equipped_weapon = item
                    slow_print(f"> Automatycznie wyposażono nową broń: {item.name}.", color="cyan")
                elif isinstance(item, Armor):
                    player.equipped_armor = item
                    slow_print(f"> Automatycznie ubrano nowy pancerz: {item.name}.", color="cyan")
                elif isinstance(item, Consumable):
                    slow_print(f"> Znalazłeś paczkę leków. Wpisz komendę 'ulecz', aby jej użyć, kiedy opadniesz z sił.", color="cyan")
                
                current_location.item = None 
            else:
                slow_print("Rozglądasz się dokładnie, ale nie ma tu nic do podniesienia.", color="gray")
            pause()
                
        elif command in current_location.paths:
            current_location = current_location.paths[command]
            slow_print("\nIdziesz dalej. Gra ładuje nowe miejsce...\n", color="gray", delay=0.03)
            time.sleep(1)
            
        else:
            slow_print("[!] Nie rozumiem tej komendy. Sprawdź opcje na ekranie i wpisz odpowiednie słowo.", color="yellow")
            pause()

if __name__ == "__main__":
    main()