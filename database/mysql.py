from mysql.connector import pooling
from contextlib import contextmanager
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

# 在程序启动时初始化（通常放在模块顶部）
connection_pool = pooling.MySQLConnectionPool(
    pool_name="wyeth-tools",
    pool_size=3,
    pool_reset_session=True,
    use_pure=True,
    host="127.0.0.1",
    user="root",
    password="damon",
    database="test"
)


@contextmanager
def get_connection():
    conn = connection_pool.get_connection()
    try:
        yield conn
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()
