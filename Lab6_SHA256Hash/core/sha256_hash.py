import hashlib

def sha256_hash(text: str) -> str:
    """
    Вычисляет SHA-256 хэш для входного текста и возвращает строку в hex
    """
    # кодируем текст в UTF-8 и считаем хэш
    hash_object = hashlib.sha256(text.encode('utf-8'))
    return hash_object.hexdigest()
