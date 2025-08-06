# Connection Oracle

Este projeto fornece uma interface simples para conexão com banco de dados Oracle usando Python.

## Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd connection-oracle
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as credenciais:
```bash
cp config_template.py config.py
```

4. Edite o arquivo `config.py` com suas credenciais do Oracle.

## Uso

### Conexão básica
```python
from main import conexao_oracle

# Estabelecer conexão
conn = conexao_oracle()

if conn:
    print("Conectado com sucesso!")
    # Usar a conexão...
    conn.close()
else:
    print("Falha na conexão")
```

### Testar conexão
```python
from main import testar_conexao

if testar_conexao():
    print("Conexão funcionando!")
else:
    print("Problema na conexão")
```

### Executar o script principal
```bash
python main.py
```

## Estrutura do Projeto

- `main.py` - Módulo principal com funções de conexão
- `config.py` - Configurações sensíveis (não versionado)
- `config_template.py` - Template para configurações
- `requirements.txt` - Dependências do projeto
- `.gitignore` - Arquivos ignorados pelo Git

## Segurança

⚠️ **IMPORTANTE**: O arquivo `config.py` contém informações sensíveis e não deve ser commitado no controle de versão. Ele já está incluído no `.gitignore`.

## Dependências

- cx_Oracle >= 8.3.0
- Python >= 3.6

## Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature
3. Commit suas alterações
4. Push para a branch
5. Abra um Pull Request
