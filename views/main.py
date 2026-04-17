import telebot
import os

from dotenv import load_dotenv
import traceback
from ..models import download_photo_handler, logging_handler
from ..views import markups
from ..controllers import news_api_controller

load_dotenv()
bot = telebot.TeleBot(os.getenv("TELEGRAM_API_KEY"))
start_markup = markups.render_start_markup()

@bot.message_handler(["start"])
def send_message_star(message: telebot.types.Message):
    bot.send_message(
        message.chat.id,
        "Привет! Это бот для рассылки новостей\n"
        "Нажми на одну из кнопок чтобы получить список последних новостей:",
        reply_markup=start_markup
    )
@bot.callback_query_handler(func=lambda call: True)
def handle_callback_query(callback_query: telebot.types.CallbackQuery):
    try:
        latest_news_array = news_api_controller.get_latest_news_by_category(callback_query.data)
        for i in range(10):
            try:
                bot.send_photo(
                    callback_query.message.chat.id,
                    download_photo_handler.download_photo(latest_news_array[i]['image']),
                    caption=(
                        f"Новость: {latest_news_array[i]['title']}\n"
                        f"{latest_news_array[i]['description']}\n"
                        f"Источник: {latest_news_array[i]['source']['name']}"
                    )
                    )
            except ConnectionError as e:
                logging_handler.write_error_log(traceback.format_exc())
                continue
            except Exception as e:
                logging_handler.write_error_log(traceback.format_exc())
                bot.send_message(callback_query.message.chat.id,
                                "Произошла ошибка при отправке новостей. Пожалуйста повторите попытку позже.")
    except ConnectionError:
        logging_handler.write_error_log(traceback.format_exc())
        bot.send_message(callback_query.message.chat.id, "Произошла ошибка при отправке новостей. Пожалуйста повторите попытку позже.")

bot.polling(none_stop=True)