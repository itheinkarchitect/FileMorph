from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup,
                            ReplyKeyboardMarkup, KeyboardButton)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder



file_convertible = {
    "pdf": ["txt", "docx"],
    "docx": ["pdf", "txt"],
    "txt": ["pdf", "docx"],
    "jpeg": ["png", "pdf"],
    "png": ["jpeg", "pdf"]
}
def create_file_format_keyboard(file_format):
    builder = InlineKeyboardBuilder()
    for format in file_convertible.get(file_format, []):
        builder.add(InlineKeyboardButton(text=format, callback_data=f"convert_to_{format}"))
    builder.adjust(3)  
    return builder.as_markup()