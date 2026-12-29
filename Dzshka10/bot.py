import logging
import telebot

from config import require_token
from game import HEROES
import handlers
from keyboards import main_keyboard

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

bot = telebot.TeleBot(require_token())


@bot.message_handler(commands=["start"])
def on_start(message):
    first_name = message.from_user.first_name if message.from_user else None
    bot.send_message(
        message.chat.id,
        handlers.start_text(first_name),
        reply_markup=main_keyboard(),
    )


@bot.message_handler(commands=["help"])
@bot.message_handler(func=lambda m: m.text == "Допомога")
def on_help(message):
    bot.send_message(message.chat.id, handlers.help_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["heroes"])
def on_heroes(message):
    bot.send_message(message.chat.id, handlers.heroes_list_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["enemies"])
@bot.message_handler(func=lambda m: m.text == "Вороги")
def on_enemies(message):
    bot.send_message(message.chat.id, handlers.enemies_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["shop"])
@bot.message_handler(func=lambda m: m.text == "Магазин")
def on_shop(message):
    bot.send_message(message.chat.id, handlers.shop_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["drop"])
def on_drop(message):
    bot.send_message(message.chat.id, handlers.drop_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["about"])
def on_about(message):
    bot.send_message(message.chat.id, handlers.about_text(), reply_markup=main_keyboard())


@bot.message_handler(func=lambda m: m.text in HEROES)
def on_hero_button(message):
    bot.send_message(
        message.chat.id,
        handlers.hero_info_text(message.text),
        reply_markup=main_keyboard(),
    )


@bot.message_handler(content_types=["text"], func=lambda m: not m.text.startswith("/"))
def echo(message):
    bot.reply_to(message, message.text)


if __name__ == "__main__":
    logger.info("Бот запущено. Зупинити: Ctrl+C")
    bot.infinity_polling(skip_pending=True)