class Enemy:
    def __init__(self, name, description, hp, attack, armor, speed, xp_reward, color):
        self.name = name
        self.description = description
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.armor = armor
        self.speed = speed
        self.xp_reward = xp_reward
        self.color = color

    def take_damage(self, damage):
        actual_damage = max(1, damage - self.armor)
        self.hp -= actual_damage
        return actual_damage

    def is_alive(self):
        return self.hp > 0

class Bodyguard(Enemy):
    def __init__(self):
        super().__init__(
            name="Ochroniarz Zewnętrzny", 
            description="Ubrany w tani, taktyczny garnitur. Zwykły cyngiel na usługach Konsorcjum. Pół twarzy ma zasłonięte maską filtrującą smog. Nerwowo odbezpiecza broń.",
            hp=12, attack=3, armor=0, speed=4, xp_reward=50, color="red"
        )

class PatrolLeader(Enemy):
    def __init__(self):
        super().__init__(
            name="Dowódca Patrolu", 
            description="Weteran wojen korporacyjnych. Nosi lekki pancerz balistyczny z logo Edenu. Jego lewe oko to optyczny implant namierzający. Chłodny, kalkulujący profesjonalista.",
            hp=15, attack=5, armor=1, speed=5, xp_reward=70, color="yellow"
        )

class FixerVIP(Enemy):
    def __init__(self):
        super().__init__(
            name="Elitarny Łowca (VIP)", 
            description="Wysoko postawiony 'sprzątacz' Konsorcjum. Nosi płaszcz warty więcej niż ta cała dzielnica. Pod skórą jego dłoni widać subtelne zarysy drogich, wojskowych wszczepów wzmacniających refleks.",
            hp=25, attack=5, armor=2, speed=7, xp_reward=90, color="magenta"
        )

class DirectorVIP(Enemy):
    def __init__(self):
        super().__init__(
            name="Dyrektor Operacyjny (VIP)", 
            description="Człowiek pociągający za sznurki w Konsorcjum. Pozornie bezbronny w swoim nieskazitelnym garniturze, ale jego ciało to w dużej mierze najdroższa, nielegalna cybernetyka bojowa. Patrzy na ciebie z pogardą.",
            hp=35, attack=6, armor=4, speed=6, xp_reward=200, color="cyan"
        )