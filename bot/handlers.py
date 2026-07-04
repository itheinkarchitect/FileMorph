import pathlib
from pathlib import Path
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
import bot.keyboards as keyboards
from converters.txt_to_pdf import txt_to_pdf

router = Router()

uploads_dir = pathlib.Path(__file__).parent.parent / "storage" / "uploads"
outputs_dir = pathlib.Path(__file__).parent.parent / "storage" / "outputs"
uploads_dir.mkdir(parents=True, exist_ok=True)
outputs_dir.mkdir(parents=True, exist_ok=True)

last_uploaded = {}  # Словарь для хранения последнего загруженного файла для каждого пользователя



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
    txt_to_pdf(input_file, output_file)
    await callback_query.message.answer_document(FSInputFile(output_file))
