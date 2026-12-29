from game import HEROES, get_drop_text, get_enemies_text, get_shop_text


def start_text(first_name: str | None) -> str:
    name = first_name or "гравцю"
    return (
        f"Привіт, {name}! Це RPG-бот за твоєю грою.\n"
        "Тисни «Маша», щоб подивитися її характеристики, або напиши /help."
    )


def help_text() -> str:
    return (
        "Команди бота:\n"
        "/start — привітання та клавіатура\n"
        "/help — список команд\n"
        "/heroes — список героїв (або натисни «Маша»)\n"
        "/enemies — характеристики ворогів\n"
        "/shop — магазин мечів\n"
        "/drop — випадковий дроп предметів\n"
        "/about — про бота"
    )


def about_text() -> str:
    return "RPG Bot на базі telebot — герої, вороги, дроп і магазин мечів."


def hero_info_text(hero_name: str) -> str:
    hero = HEROES.get(hero_name)
    if not hero:
        return "Героя не знайдено."
    return hero.info()


def heroes_list_text() -> str:
    return "\n".join(hero.info() for hero in HEROES.values())


def enemies_text() -> str:
    return get_enemies_text()


def shop_text() -> str:
    return get_shop_text()


def drop_text() -> str:
    return get_drop_text(count=3)