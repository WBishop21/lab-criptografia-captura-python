from pathlib import Path
from cryptography.fernet import Fernet

# Acessando diretorio atual
dir_atual = Path.cwd()

# Lendo chave simetrica
key_symm = Path("key_symm.key").read_bytes()

# Lendo arquivos e descriptografando
for arqs in dir_atual.iterdir():
	if arqs.is_file() and arqs.suffix not in (".py",".key",".pem"):
		arq_cryp = arqs.read_bytes()
		decryp_data = Fernet(key_symm).decrypt(arq_cryp)
# Gravando dados descriptografado no arquivo
		arq_decryp = arqs.write_bytes(decryp_data)



