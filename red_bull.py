from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder
import asyncio

TOKEN = "8992293158:AAGlI7hO-QSIKx3JaS-B_g5zMUuNj9LbrVk"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# =========================
# КЛАВИАТУРЫ
# =========================

def main_menu():
    kb = InlineKeyboardBuilder()

    kb.button(text="Напиток 🥤", callback_data="drink")
    kb.button(text="История 📜", callback_data="history")
    kb.button(text="Спорт 🏎️", callback_data="sport")

    kb.adjust(1)

    return kb.as_markup()


def drinks_menu():
    kb = InlineKeyboardBuilder()

    kb.button(text="Original ⚡", callback_data="original")
    kb.button(text="Sugarfree 🩶", callback_data="sugarfree")
    kb.button(text="Zero ⚫", callback_data="zero")
    kb.button(text="Red Edition 🍉", callback_data="red")
    kb.button(text="Blue Edition 🫐", callback_data="blue")
    kb.button(text="Yellow Edition 🌴", callback_data="yellow")
    kb.button(text="Green Edition 🌵", callback_data="green")
    kb.button(text="White Edition 🥥", callback_data="white")
    kb.button(text="Apricot Edition 🍑", callback_data="apricot")

    kb.button(text="Назад 🔙", callback_data="back")

    kb.adjust(1)

    return kb.as_markup()


def back_button():
    kb = InlineKeyboardBuilder()

    kb.button(text="Назад 🔙", callback_data="back")

    return kb.as_markup()


# =========================
# START
# =========================

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! Ты попал в Red Bull Museum, тут ты можешь ознакомится с компанией Red Bull, напитками и спортивными достижениями.\n\n"
        "Для продолжения используй меню 👇",
        reply_markup=main_menu()
    )


# =========================
# НАЗАД
# =========================

@dp.callback_query(F.data == "back")
async def back(callback: CallbackQuery):
    await callback.message.edit_text(
        "Главное меню 👇",
        reply_markup=main_menu()
    )
    await callback.answer()


# =========================
# НАПИТКИ
# =========================

@dp.callback_query(F.data == "drink")
async def drinks(callback: CallbackQuery):
    await callback.message.edit_text(
        "🥤 Выберите вкус Red Bull:",
        reply_markup=drinks_menu()
    )
    await callback.answer()


@dp.callback_query(F.data == "original")
async def original(callback: CallbackQuery):
    await callback.message.edit_text(
        "⚡ Original\n\n"
        "Классический Red Bull Energy Drink.\n\n"
        "Содержит кофеин, таурин, витамины группы B и сахар.\n"
        "Именно этот вкус появился первым в 1987 году.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "sugarfree")
async def sugarfree(callback: CallbackQuery):
    await callback.message.edit_text(
        "🩶 Sugarfree\n\n"
        "Версия без сахара.\n"
        "Сохраняет характерный вкус Red Bull благодаря подсластителям.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "zero")
async def zero(callback: CallbackQuery):
    await callback.message.edit_text(
        "⚫ Zero\n\n"
        "Не содержит сахара.\n"
        "Обладает собственной уникальной формулой вкуса.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "red")
async def red(callback: CallbackQuery):
    await callback.message.edit_text(
        "🍉 Red Edition\n\n"
        "Освежающий вкус арбуза.\n"
        "Один из самых популярных фруктовых вариантов.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "blue")
async def blue(callback: CallbackQuery):
    await callback.message.edit_text(
        "🫐 Blue Edition\n\n"
        "Яркий вкус черники с приятным ягодным ароматом.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "yellow")
async def yellow(callback: CallbackQuery):
    await callback.message.edit_text(
        "🌴 Yellow Edition\n\n"
        "Тропический вкус с фруктовыми нотами.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "green")
async def green(callback: CallbackQuery):
    await callback.message.edit_text(
        "🌵 Green Edition\n\n"
        "Вкус кактусового фрукта.\n"
        "Один из самых необычных вкусов линейки.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "white")
async def white(callback: CallbackQuery):
    await callback.message.edit_text(
        "🥥 White Edition\n\n"
        "Сочетание кокоса и ягод асаи.",
        reply_markup=back_button()
    )
    await callback.answer()


@dp.callback_query(F.data == "apricot")
async def apricot(callback: CallbackQuery):
    await callback.message.edit_text(
        "🍑 Apricot Edition\n\n"
        "Насыщенный вкус абрикоса с клубничными нотками.",
        reply_markup=back_button()
    )
    await callback.answer()


# =========================
# ИСТОРИЯ
# =========================

@dp.callback_query(F.data == "history")
async def history(callback: CallbackQuery):
    await callback.message.edit_text(
        "📜 ИСТОРИЯ RED BULL\n\n"
        "ОСНОВАНИЕ\n"
        "1984\n\n"
        "В течение трех лет, с 1984 по 1987, Дитрих Матешиц работал над формулой Red Bull, позиционированием бренда, упаковкой и маркетинговой концепцией.\n\n"
        "ПЕРВЫЙ ЗАПУСК\n"
        "1 апреля 1987 года\n\n"
        "1 апреля 1987 года в Австрии появился Red Bull Energy Drink.\n\n"
        "СОТРУДНИКИ\n"
        "21 924\n\n"
        "На конец 2025 года персонал Red Bull составил 21 924 человека.\n\n"
        "ПРОДАЖИ В 2025 ГОДУ\n"
        "13,969 млрд банок напитка.",
        reply_markup=back_button()
    )
    await callback.answer()


# =========================
# СПОРТ
# =========================

@dp.callback_query(F.data == "sport")
async def sport(callback: CallbackQuery):
    await callback.message.edit_text(
        "🏎️ СПОРТ RED BULL\n\n"
        "Red Bull — глобальный спортивный бренд и медиагигант.\n\n"
        "Основные направления:\n\n"
        "• Авто- и мотоспорт\n"
        "• Футбол\n"
        "• Экстрим и фристайл\n\n"
        "Компания владеет гоночными командами, футбольными клубами и проводит крупные спортивные соревнования по всему миру.",
        reply_markup=back_button()
    )
    await callback.answer()


# =========================
# ЗАПУСК БОТА
# =========================

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())