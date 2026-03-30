import requests
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "8609001889:AAG9EFaKG-xHbDZ74dEi8MDZ0XhLrU0__OU"  # вставь токен от BotFather

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# Русские ранги → английские
RANKS_RU = {
    "Рекрут": "Herald",
    "Страж": "Guardian",
    "Рыцарь": "Crusader",
    "Герой": "Archon",
    "Легенда": "Legend",
    "Властелин": "Ancient",
    "Божество": "Divine",
    "Титан": "Immortal"
}

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer(
        "Введи: Hero;Ранг\n"
        "Пример: Lone Druid;Рекрут"
    )

@dp.message_handler()
async def get_hero_wr(msg: types.Message):
    try:
        hero_name, rank_rus = [x.strip() for x in msg.text.split(";")]

        rank_en = RANKS_RU.get(rank_rus)
        if not rank_en:
            await msg.answer("Неверный ранг")
            return

        # Получаем список героев
        heroes = requests.get("https://api.opendota.com/api/heroes").json()
        hero = next((h for h in heroes if h["localized_name"].lower() == hero_name.lower()), None)

        if not hero:
            await msg.answer("Герой не найден")
            return

        hero_id = hero["id"]

        # Получаем статистику
        stats = requests.get("https://api.opendota.com/api/heroes").json()
        hero_stat = next((h for h in stats if h["id"] == hero_id), None)

        if hero_stat:
            winrate = hero_stat.get("pro_win", 0) / hero_stat.get("pro_pick", 1) * 100
            await msg.answer(f"{hero_name} ({rank_rus}): {winrate:.2f}% WR")
        else:
            await msg.answer("Нет данных")

    except:
        await msg.answer("Формат: Hero;Ранг\nПример: Lone Druid;Рекрут")

if name == "__main__":
    executor.start_polling(dp)