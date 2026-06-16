import ecdsa, os

class ECCCipher:
    def __init__(self):
        # Đảm bảo thư mục lưu khóa tồn tại
        if not os.path.exists('cipher/ecc/keys'):
            os.makedirs('cipher/ecc/keys')

    def generate_keys(self):
        # Tạo khóa riêng tư (SigningKey)
        sk = ecdsa.SigningKey.generate(curve=ecdsa.SECP256k1) 
        # Lấy khóa công khai (VerifyingKey)
        vk = sk.get_verifying_key()
        
        # Lưu khóa vào file PEM
        with open('cipher/ecc/keys/privateKey.pem', 'wb') as p:
            p.write(sk.to_pem())
        with open('cipher/ecc/keys/publicKey.pem', 'wb') as p:
            p.write(vk.to_pem())

    def load_keys(self):
        # Đọc khóa từ file
        with open('cipher/ecc/keys/privateKey.pem', 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
        with open('cipher/ecc/keys/publicKey.pem', 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
        return sk, vk

    def sign(self, message, key):
        # Ký dữ liệu bằng khóa riêng tư
        return key.sign(message.encode('utf-8'))

    def verify(self, message, signature, key):
        try:
            # Xác thực chữ ký bằng khóa công khai
            return key.verify(signature, message.encode('utf-8'))
        except ecdsa.BadSignatureError:
            return False