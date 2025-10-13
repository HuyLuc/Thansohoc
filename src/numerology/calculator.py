# Numerology calculator: calculate numerology indices
# src/numerology/calculator.py
from datetime import datetime

class NumerologyCalculator:
    
    LETTER_VALUES = {
        'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8, 'i': 9,
        'j': 1, 'k': 2, 'l': 3, 'm': 4, 'n': 5, 'o': 6, 'p': 7, 'q': 8, 'r': 9,
        's': 1, 't': 2, 'u': 3, 'v': 4, 'w': 5, 'x': 6, 'y': 7, 'z': 8,
        # Thêm bảng chuyển đổi tiếng Việt
        'á': 1, 'à': 1, 'ả': 1, 'ã': 1, 'ạ': 1,
        # ... (bổ sung đầy đủ)
    }
    
    @staticmethod
    def reduce_to_single_digit(num, master_numbers=[11, 22, 33]):
        """Rút gọn về số đơn, trừ số chủ đạo"""
        while num > 9 and num not in master_numbers:
            num = sum(int(digit) for digit in str(num))
        return num
    
    def calculate_life_path(self, birthdate):
        """Số đường đời"""
        if isinstance(birthdate, str):
            birthdate = datetime.strptime(birthdate, "%d/%m/%Y")
        
        day = self.reduce_to_single_digit(birthdate.day)
        month = self.reduce_to_single_digit(birthdate.month)
        year = self.reduce_to_single_digit(birthdate.year)
        
        life_path = self.reduce_to_single_digit(day + month + year)
        return life_path
    
    def calculate_expression_number(self, full_name):
        """Số biểu đạt (từ tên)"""
        full_name = full_name.lower().replace(" ", "")
        total = sum(self.LETTER_VALUES.get(char, 0) for char in full_name)
        return self.reduce_to_single_digit(total)
    
    def calculate_soul_urge(self, full_name):
        """Số linh hồn (nguyên âm)"""
        vowels = "aeiouáàảãạăắằẳẵặâấầẩẫậéèẻẽẹêếềểễệíìỉĩịóòỏõọôốồổỗộơớờởỡợúùủũụưứừửữự"
        full_name = full_name.lower().replace(" ", "")
        total = sum(self.LETTER_VALUES.get(char, 0) for char in full_name if char in vowels)
        return self.reduce_to_single_digit(total)
    
    def get_all_numbers(self, full_name, birthdate):
        """Tính tất cả chỉ số"""
        return {
            'life_path': self.calculate_life_path(birthdate),
            'expression': self.calculate_expression_number(full_name),
            'soul_urge': self.calculate_soul_urge(full_name),
            'birthday': self.reduce_to_single_digit(
                datetime.strptime(birthdate, "%d/%m/%Y").day
            )
        }