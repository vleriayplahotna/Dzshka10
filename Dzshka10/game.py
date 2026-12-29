import random


class Hero:
    def __init__(self, name, hp=100, attack=15, money=130):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.money = money

    def info(self) -> str:
        return (
            f"Герой: {self.name} | HP: {self.hp} | "
            f"Атака: {self.attack} | Гроші: {self.money}"
        )


class Enemies:
    def __init__(
        self,
        name,
        hp=10000,
        attack=1500,
        immunitytoheat=50,
        aggression=70,
        toxicBlock=0,
        magic_of_the_mindBloc=0,
        coldBlock=0,
    ):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.immunitytoheat = immunitytoheat
        self.aggression = aggression
        self.toxicBlock = toxicBlock
        self.magic_of_the_mindBloc = magic_of_the_mindBloc
        self.coldBlock = coldBlock

    def info(self) -> str:
        text = (
            f"Ворог: {self.name} | HP: {self.hp} | Атака: {self.attack} | "
            f"Імунітет: {self.immunitytoheat} | Агресія: {self.aggression}"
        )
        if self.toxicBlock > 0:
            text += f" | Токсичний блок: {self.toxicBlock}"
        if self.magic_of_the_mindBloc > 0:
            text += f" | Блок магії розуму: {self.magic_of_the_mindBloc}"
        if self.coldBlock > 0:
            text += f" | Блок холоду: {self.coldBlock}"
        return text


class Ghost(Enemies):
    def __init__(self, name="Ghost", hp=10000, attack=1500, immunitytoheat=50, aggression=70, toxicBlock=30):
        super().__init__(name, hp, attack, immunitytoheat, aggression, toxicBlock=toxicBlock)


class Golems(Enemies):
    def __init__(self, name="Golems", hp=10000, attack=1500, immunitytoheat=50, aggression=70, magic_of_the_mindBloc=60):
        super().__init__(name, hp, attack, immunitytoheat, aggression, magic_of_the_mindBloc=magic_of_the_mindBloc)


class Vampires(Enemies):
    def __init__(self, name="Vampires", hp=10000, attack=1500, immunitytoheat=50, aggression=70, coldBlock=26):
        super().__init__(name, hp, attack, immunitytoheat, aggression, coldBlock=coldBlock)


class Cemetery(Ghost):
    def __init__(self, name="Cemetery", hp_bonus=1000, attack_bonus=1000):
        super().__init__(name=name)
        self.hp += hp_bonus
        self.attack += attack_bonus


class Sword:
    def __init__(self, name, rarity, attack=15, price=13000):
        self.name = name
        self.rarity = rarity
        self.attack = attack
        self.price = price

    def info(self) -> str:
        return (
            f"• {self.name} ({self.rarity}) — +{self.attack} атаки | Ціна: {self.price}"
        )


HEROES = {
    "Валерія": Hero("Валерія", hp=150, attack=1699, money=1500),
    "Маша": Hero("Маша", hp=120, attack=1488, money=1488),
    "Міша": Hero("Міша", hp=29, attack=28),
    "Вишняк": Hero("Вишняк", hp=128, attack=1200, money=1000),
}

ENEMIES = [
    Ghost("Ghost"),
    Golems("Golems"),
    Vampires("Vampires"),
    Cemetery(),
    Enemies("Rein", hp=12000, immunitytoheat=65),
    Enemies("Adam", attack=1700, immunitytoheat=30, aggression=70),
    Enemies("Night"),
]

ITEMS_POOL = [
    Sword("Іржавий клинок", "Звичайний", attack=25, price=500),
    Sword("Клинок сутінків", "Рідкісний", attack=120, price=4500),
    Sword("Вогняний меч", "Епічний", attack=340, price=13000),
    Sword("Крижаний фламберг", "Епічний", attack=310, price=12500),
    Sword("Меч вічного короля", "Легендарний", attack=850, price=50000),
]


def get_enemies_text() -> str:
    return "\n".join(enemy.info() for enemy in ENEMIES)


def get_shop_text() -> str:
    lines = ["МАГАЗИН МЕЧІВ:"]
    lines.extend(sword.info() for sword in ITEMS_POOL)
    return "\n".join(lines)


def get_drop_text(count: int = 3) -> str:
    dropped = random.sample(ITEMS_POOL, min(count, len(ITEMS_POOL)))
    lines = [f"Випало предметів ({len(dropped)}):"]
    lines.extend(sword.info() for sword in dropped)
    return "\n".join(lines)