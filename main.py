import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import *
from database import *

bot = telebot.TeleBot(TOKEN)
def make_markup():
    markup = InlineKeyboardMarkup()#make keyboard
    markup.row_width = 1
    markup.add(
        InlineKeyboardButton("сгенирировать карточку", callback_data="kard"),
        InlineKeyboardButton("сгенирировать условия", callback_data="world"))
    return markup
@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, "Привет! Я бот, который генирирует карточки для игры в бункер, что ты хочешь. если нужны правила игры /info", reply_markup=make_markup())

@bot.callback_query_handler(func=lambda call: call.data in ['kard', 'world'])# ловит значение кнопки
def callback_handler(call):
    if call.data == 'kard':
        manager = DB_Manager('database.db')
        profession = manager.random_profession()
        health = manager.random_health()
        hobby = manager.random_hobby()
        character_trait = manager.random_character_trait()
        skills = manager.generate_skills()
        biological_data = manager.generate_biological_data()
        bagage = manager.generate_bagage()
        bot.send_message(call.message.chat.id, 
                            f"Профессия: {profession}\n"
                            f"здоровье: {health}\n"
                            f"Хобби: {hobby}\n"
                            f"Черты характера: {character_trait}\n"
                            f"Навыки: {skills}\n"
                            f"Биологические данные: {biological_data}\n"
                            f"Багаж: {bagage}"
                         )#characteristic = [manager,profession,health,hobby,character_trait,skills,biological_data,bagage]
        
                                       
    elif call.data == 'world':
        manager = DB_Manager('database.db')
        bunker = manager.generate_bunker()
        catastrophe = manager.generate_world()
        bot.send_message(call.message.chat.id, 
                        f"ваш бункер: {bunker} \n" 
                        f"ваша катастрофа  {catastrophe}"
                        )
        


@bot.message_handler(commands=['info'])
def info(message):
    bot.send_message(message.chat.id, 
                     "цель игры Выжить и попасть в бункер после катастрофы, доказав остальным игрокам, что ты полезнее остальных." + '\n'
                     "Правила игры: Каждый игрок получает уникальную карточку с характеристиками персонажа, включая профессию, здоровье, хобби, черты характера, навыки, биологические данные и багаж. "+ '\n'
                     "описываем катастрофу и условия выживания. Игроки обсуждают свои стратегии выживания и пытаются убедить других в своей полезности для группы. "+ '\n'
                     "игроки ходят по кругу и открывают по 1 карточке с характеристиками, обсуждая и планируя свои действия в условиях выживания. "+ '\n'
                     "Игра продолжается до тех пор, пока не останется 2 игрока или группа игроков, которые смогут попасть в бункер.")
bot.polling(none_stop=True)