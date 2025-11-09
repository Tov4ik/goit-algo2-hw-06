import mmh3 

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def add(self, item):
        if not isinstance(item, str) or not item:
            # Не додаємо невалідні елементи
            return 
            
        for i in range(self.num_hashes):
            hash_value = mmh3.hash(item, i)
            index = hash_value % self.size
            self.bit_array[index] = 1

    def contains(self, item):
        if not isinstance(item, str) or not item:
            return False
            
        for i in range(self.num_hashes):
            hash_value = mmh3.hash(item, i)
            index = hash_value % self.size
            if self.bit_array[index] == 0:
                # Точно не належить
                return False
                
        # Можливо, належить (false positive)
        return True

def check_password_uniqueness(bloom_filter, passwords_to_check):
    # Перевіряє список паролів на унікальність за допомогою фільтра Блума.
    results = {}
    for password in passwords_to_check:
        if bloom_filter.contains(password):
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"
    return results

if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    print("Створення фільтра Блума (size=1000, num_hashes=3)...")
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    print(f"Додавання {len(existing_passwords)} існуючих паролів у фільтр...")
    for password in existing_passwords:
        bloom.add(password)
    print("Додавання завершено.")

    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    print(f"Перевірка {len(new_passwords_to_check)} нових паролів...")
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    print("\n--- Результати перевірки ---")
    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")