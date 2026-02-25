import torch
import numpy as np
from PIL import Image
import io
import requests

class SendToTelegramDocument:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "images": ("IMAGE",),
                "bot_token": ("STRING", {"multiline": False, "default": "ВАШ_ТОКЕН_БОТА"}),
                "chat_id": ("STRING", {"multiline": False, "default": "ВАШ_CHAT_ID"}),
            },
        }

    RETURN_TYPES = ()
    FUNCTION = "send_to_tg"
    OUTPUT_NODE = True
    CATEGORY = "Telegram"

    def send_to_tg(self, images, bot_token, chat_id):
        # Обрабатываем каждое изображение в батче
        for image in images:
            # Конвертируем тензор ComfyUI в массив NumPy, а затем в PIL Image
            i = 255. * image.cpu().numpy()
            img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))
            
            # Создаем буфер в оперативной памяти (без сохранения на диск)
            img_byte_arr = io.BytesIO()
            img.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)
            
            # Отправляем в Telegram как документ (без сжатия)
            url = f"https://api.telegram.org/bot{bot_token}/sendDocument"
            files = {'document': ('generation.png', img_byte_arr, 'image/png')}
            data = {'chat_id': chat_id}
            
            try:
                response = requests.post(url, data=data, files=files)
                response.raise_for_status()
                print("Успешно отправлено в Telegram!")
            except Exception as e:
                print(f"Ошибка при отправке в Telegram: {e}")

        return ()

# Регистрация ноды в ComfyUI
NODE_CLASS_MAPPINGS = {
    "SendToTelegramDocument": SendToTelegramDocument
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "SendToTelegramDocument": "Send to Telegram (Document)"
}
