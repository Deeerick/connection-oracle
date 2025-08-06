import cx_Oracle

from typing import Optional
from config import ORACLE_CONFIG


def conexao_oracle() -> Optional[cx_Oracle.Connection]:
    """
    Estabelece conexão com banco de dados Oracle.
    
    Returns:
        cx_Oracle.Connection: Objeto de conexão se bem-sucedida.
        None: Se a conexão falhar.
    """
    try:
        print("Tentando estabelecer conexão com Oracle...")
        
        orac_conn = cx_Oracle.connect(
            user=ORACLE_CONFIG['user'],
            password=ORACLE_CONFIG['password'],
            dsn=ORACLE_CONFIG['dsn']
        )
        
        print("Conexão com Oracle estabelecida com sucesso")
        return orac_conn
        
    except cx_Oracle.DatabaseError as e:
        print(f"Erro de banco de dados: {e}")
        return None
    
    except Exception as e:
        print(f"Erro inesperado ao conectar com Oracle: {e}")
        return None


def testar_conexao() -> bool:
    """
    Testa a conexão com o banco de dados Oracle.
    
    Returns:
        bool: True se a conexão for bem-sucedida, False caso contrário.
    """
    conn = conexao_oracle()
    if conn:
        try:
            # Testa a conexão executando uma query simples
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM DUAL")
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if result:
                print("Teste de conexão bem-sucedido")
                return True
        except Exception as e:
            print(f"Erro durante teste de conexão: {e}")
            if conn:
                conn.close()
    
    return False


if __name__ == "__main__":
    # Testar conexão
    if testar_conexao():
        print("✓ Conexão com Oracle funcionando corretamente")
    else:
        print("✗ Falha na conexão com Oracle")
