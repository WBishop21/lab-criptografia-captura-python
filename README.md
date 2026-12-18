# Laboratório Prático - Simulação de Ransomware e Keylogger em Python

> **Aviso de escopo:** Projeto prático desenvolvido exclusivamente em ambiente isolado e controlado para fins educacionais, estudo do comportamento de malwares, análise de falhas e reflexão sobre defesas em cibersegurança.

## Objetivos e Escopo do Projeto

Reúne os experimentos realizados em laboratório para compreender na prática o funcionamento de rotinas de **criptografia/descriptografia de arquivos** e **captura de digitação com exfiltração via SMTP**, além de analisar como essas ameaças exploram falhas técnicas e comportamentais e quais controles ajudam a preveni-las ou detectá-las.

## Ambiente e Tecnologias

- **Host de controle / laboratório:** Kali Linux (sessão interativa / `reverse_tcp`)
- **Host alvo:** VM Windows 10
- **Linguagem:** Python 3.15
- **Bibliotecas e módulos:** `cryptography`, `pynput`, `smtplib` e `email.message`

---

## 1. Ransomware Simulado (Criptografia e Descriptografia)

### Script de Criptografia (`ran_cryp.py`)

O script atua sobre os arquivos de teste no diretório alvo aplicando criptografia simétrica para tornar o conteúdo ilegível, gerando uma chave simétrica (`key_symm.key`) que é transferida para o ambiente de controle antes da limpeza local. *(Nota: no cenário completo de ransomware, costuma haver uma nota de resgate informando instruções/condições; neste experimento de laboratório, o foco foi validar o ciclo de cifragem, exfiltração controlada da chave e restauração integral dos arquivos de teste.)*

**Conectado no host alvo.**
![Conectado no host alvo](images/Pasted%20image%2020261212094716.png)

**Copiando script para o alvo.**
![Copiando script para o alvo](images/Pasted%20image%2020261212094810.png)

**Criptografando arquivos no host alvo.**
![Criptografando arquivos no host alvo](images/Pasted%20image%2020261212095426.png)

**Abrindo documento de teste criptografado.**
![Abrindo documento de teste criptografado](images/Pasted%20image%2020261212095540.png)

**Extraindo chave simétrica e removendo do sistema.**
![Extraindo chave simétrica e removendo do sistema](images/Pasted%20image%2020261212095655.png)

**Removendo script de criptografia do sistema alvo.**
![Removendo script de criptografia do sistema alvo](images/Pasted%20image%2020261212100209.png)

### Script de Descriptografia (`ran_decryp.py`)

Com a chave simétrica (`key_symm.key`) recuperada no host de controle, o script de descriptografia é enviado ao alvo para reverter a cifragem dos arquivos de teste e restaurar o conteúdo original, seguido da remoção dos artefatos de recuperação do sistema.

**Transferindo chave e script de descriptografia para o alvo.**
![Transferindo chave e script de descriptografia para o alvo](images/Pasted%20image%2020261212100302.png)

**Descriptografando arquivos.**
![Descriptografando arquivos](images/Pasted%20image%2020261212100352.png)

**Abrindo arquivo de teste descriptografado.**
![Abrindo arquivo de teste descriptografado](images/Pasted%20image%2020261212100413.png)

**Removendo script de descriptografia e chave do sistema alvo.**
![Removendo script de descriptografia e chave do sistema alvo](images/Pasted%20image%2020261212100622.png)

---

## 2. Keylogger Simulado e Exfiltração por E-mail

`log_keyb.py`

O script utiliza `pynput.keyboard.Listener` para registrar teclas digitadas em um arquivo de log (`arq_log.txt`), tratando teclas especiais (`Space`, `Backspace`, `Enter`, `Tab`, `Esc`) e ignorando teclas modificadoras listadas em `ignr`. Durante os testes em sessão remota (`reverse_tcp`), foi necessário tratar casos em que `tec.char` retorna `None` para evitar `TypeError` em sessões não interativas. Ao atingir o limite configurado em `limit_car`, a função `envio_email` envia o conteúdo acumulado via SMTP (`smtp.gmail.com:587` com `STARTTLS`) e limpa o arquivo de log apenas quando o envio é concluído sem erro.

### Execução, Furtividade e Considerações sobre Artefatos
- **Execução via `shell` do Meterpreter (sem `.pyw`):** a extensão `.pyw` não foi utilizada neste experimento. O script foi executado diretamente como `log_keyb.py` a partir do `shell` do Meterpreter, o que não abriu uma janela de console no desktop da VM Windows 10, mas manteve o processo visível no Gerenciador de Tarefas (*Task Manager*).
- **Exposição do arquivo `.txt`:** gravar o log em texto claro em disco facilita a identificação do artefato em inspeções locais; em laboratório, avalia-se o uso de diretórios de teste isolados (como `pasta_escondida`), limpeza após envio ou manutenção temporária do buffer em memória, assumindo o risco de perda de dados não enviados se o processo for interrompido.

### Evidências de Execução

**Enviado script para o alvo.**
![Enviado script para o alvo](images/Pasted%20image%2020261216195552.png)

**Executando script de coleta e envio.**
![Executando script de coleta e envio](images/Pasted%20image%2020261216201247.png)

**E-mails recebidos na caixa de e-mail de teste.**
![E-mail recebido 1](images/Pasted%20image%2020261216201356.png)
![E-mail recebido 2](images/Pasted%20image%2020261216201406.png)
![E-mail recebido 3](images/Pasted%20image%2020261216201415.png)

**Removendo arquivos do ambiente alvo.**
![Removendo arquivos do ambiente alvo](images/Pasted%20image%2020261216202221.png)

---

## 3. Reflexão sobre Vulnerabilidades, Brechas Humanas e Defesa

Ataques envolvendo ransomware e keyloggers costumam combinar **falhas técnicas ou operacionais** (como execução de scripts não confiáveis, permissões excessivas, ausência de segmentação ou saída de rede irrestrita) com **brechas humanas** (engenharia social, abertura de anexos/executáveis suspeitos, reutilização de senhas ou descuido na exposição de credenciais).

### Medidas de Prevenção e Defesa
- **Antivírus e EDR:** detecção baseada em assinaturas, análise heurística e monitoramento comportamental (como alterações em massa de arquivos, hooks globais de teclado ou execução suspeita de interpretadores/scripts) para bloquear ou alertar atividades anômalas.
- **Firewall e controle de rede:** restrição de conexões de saída (egress filtering), bloqueio de portas/serviços não autorizados (como saída SMTP direta de estações para servidores externos) e segmentação de rede para dificultar movimentação lateral e exfiltração de dados.
- **Sandboxing e isolamento:** execução de arquivos suspeitos ou de laboratório em ambientes isolados (VMs/sandboxes sem acesso a dados reais ou rede produtiva) para observar comportamentos com segurança e conter eventual impacto.
- **Conscientização do usuário e boas práticas:** treinamento contínuo contra phishing e engenharia social, verificação da origem de arquivos/links, uso de autenticação multifator (MFA), backups offline/testados contra ransomware e princípio do menor privilégio no dia a dia.
