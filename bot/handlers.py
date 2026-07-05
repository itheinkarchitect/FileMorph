import pathlib
import bot.keyboards as keyboards 
from pathlib import Path
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from converters.jpeg_to_pdf import jpeg_to_pdf
from converters.jpeg_to_png import jpeg_to_png
from converters.txt_to_pdf import txt_to_pdf
from converters.txt_to_docx import txt_to_docx
from converters.docx_to_txt import docx_to_txt
from converters.docx_to_pdf import docx_to_pdf
from converters.png_to_jpeg import png_to_jpeg
from converters.png_to_pdf import png_to_pdf
from converters.pdf_to_txt import pdf_to_txt
from converters.pdf_to_docx import pdf_to_docx
from utils.paths import uploads_dir, outputs_dir

router = Router()

last_uploaded = {}  

converters = {
    ("txt", "pdf"): txt_to_pdf,
    ("txt", "docx"): txt_to_docx,
    ("docx", "txt"): docx_to_txt,
    ("docx", "pdf"): docx_to_pdf,
    ("png", "jpeg"): png_to_jpeg,
    ("jpeg", "png"): jpeg_to_png,
    ("png", "pdf"): png_to_pdf,
    ("jpeg", "pdf"): jpeg_to_pdf,
    ("pdf", "txt"): pdf_to_txt,
    ("pdf", "docx"): pdf_to_docx,
}

@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer("Привет! Я бот для конвертации файлов. Отправь мне файл, и я помогу тебе его конвертировать.")

@router.message(F.document)
async def handle_document(message: Message):
    document = message.document
    file_id = document.file_id
    file = await document.bot.get_file(file_id)
    file_path = file.file_path
    file_format = pathlib.Path(document.file_name).suffix.removeprefix(".").lower()
    if file_format not in keyboards.file_convertible:
        await message.answer(f"Формат файла '{file_format}' не поддерживается для конвертации.")
        return
    keyboard = keyboards.create_file_format_keyboard(file_format)

    await document.bot.download_file(file_path, destination=uploads_dir / document.file_name)
    last_uploaded[message.from_user.id] = uploads_dir / document.file_name

    await message.answer(f"""Вы отправили файл: {document.file_name}.
                         "ID файла: {document.file_id}.
                         "Размер файла: {document.file_size} байт.
                         "Формат файла: {file_format}.
                          Я могу помочь вам с его конвертацией.""", reply_markup=keyboard)

@router.callback_query(F.data.startswith("convert_to_"))
async def handle_conversion_callback(callback_query: CallbackQuery):
    target_format = callback_query.data.removeprefix("convert_to_")
    input_file = last_uploaded[callback_query.from_user.id]
    await callback_query.answer("")
    await callback_query.message.answer(f"Вы выбрали конвертацию в формат: {target_format}.")
    output_file = outputs_dir / f"{input_file.stem}.{target_format}"
    source_format = input_file.suffix.removeprefix(".").lower()
    converter = converters.get((source_format, target_format))
    if converter:
        converter(input_file, output_file)
        await callback_query.message.answer(f"Файл успешно конвертирован в формат: {target_format}.")
        await callback_query.message.answer_document(FSInputFile(output_file))
    else:
        await callback_query.message.answer(f"Конвертация из {source_format} в {target_format} не поддерживается.")


