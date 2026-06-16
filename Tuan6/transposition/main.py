import sys
import hashlib
from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox
# Nhập giao diện Ui_MainWindow sinh ra từ file main_design.py của bạn
from main_design import Ui_MainWindow 

# ==================== BACKEND: THUẬT TOÁN BẢO MẬT ====================

def encrypt_rail_fence(text, key=3):
    if key <= 1 or not text: return text
    rail = [['\n' for _ in range(len(text))] for _ in range(key)]
    dir_down = False
    row, col = 0, 0
    for i in range(len(text)):
        if (row == 0) or (row == key - 1): dir_down = not dir_down
        rail[row][col] = text[i]
        col += 1
        row += 1 if dir_down else -1
    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n': result.append(rail[i][j])
    return "".join(result)

def decrypt_rail_fence(cipher, key=3):
    if key <= 1 or not cipher: return cipher
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if (rail[i][j] == '*') and (index < len(cipher)):
                rail[i][j] = cipher[index]
                index += 1
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        if rail[row][col] != '\n':
            result.append(rail[row][col])
            col += 1
        row += 1 if dir_down else -1
    return "".join(result)

# ==================== TRUNG GIAN: KẾT NỐI GIAO DIỆN ====================

class CryptoApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(CryptoApp, self).__init__()
        self.setupUi(self) # Khởi chạy giao diện thô
        
        # Kết nối chính xác theo tên biến trong XML của bạn
        self.btn_encry.clicked.connect(self.run_encrypt)
        self.btndecry.clicked.connect(self.run_decrypt)

    def run_encrypt(self):
        # Lấy dữ liệu từ ô txt_plaintext
        text = self.txt_plaintext.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "Thông báo", "Vui lòng nhập Plaintext cần mã hóa!")
            return
        
        # Chạy thuật toán mã hóa (khóa mặc định k=3)
        encrypted_text = encrypt_rail_fence(text, key=3)
        
        # Hiển thị kết quả lên ô txt_ciphertext
        self.txt_ciphertext.setPlainText(encrypted_text)

    def run_decrypt(self):
        # Lấy dữ liệu từ ô txt_ciphertext
        cipher = self.txt_ciphertext.toPlainText().strip()
        if not cipher:
            QMessageBox.warning(self, "Thông báo", "Vui lòng nhập Ciphertext cần giải mã!")
            return
            
        # Chạy thuật toán giải mã
        decrypted_text = decrypt_rail_fence(cipher, key=3)
        
        # Trả lại kết quả về ô txt_plaintext
        self.txt_plaintext.setPlainText(decrypted_text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CryptoApp()
    window.show()
    sys.exit(app.exec_())