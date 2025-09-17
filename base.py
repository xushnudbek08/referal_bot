import sqlite3
from config import ref_money
DB_NAME = 'referalbot.db'


def init_db():
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            full_name TEXT,
            Money REAL DEFAULT 0,
            referral_id INTEGER,
            chat_id INTEGER,
            is_blocked INTEGER DEFAULT 0
            
        )
    ''')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS Chennels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel_id TEXT,
            channel_link TEXT
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS Withdrawals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            payment_method TEXT,
            pyment_sum INTEGER
        )    
    ''')
    con.commit()
    con.close()


def block_user(user_id: int):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("UPDATE users SET is_blocked=1 WHERE user_id=?", (user_id,))
    con.commit()
    con.close()


def unblock_user(user_id: int):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("UPDATE users SET is_blocked=0 WHERE user_id=?", (user_id,))
    con.commit()
    con.close()


def add_user(user_id: int, username: str, full_name: str,chat_id: int, referral_id: int = None):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute('''
        INSERT OR IGNORE INTO users (user_id, username, full_name,chat_id, referral_id)
        VALUES (?, ?, ?, ?,?)
    ''', (user_id, username, full_name,chat_id, referral_id))

    con.commit()
    con.close()


def add_money(user_id: int, amount: float = ref_money):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute('''
        UPDATE users
        SET Money = Money + ?
        WHERE user_id = ?
    ''', (amount, user_id))

    con.commit()
    con.close()


def reset_money(user_id: int):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute('''
        UPDATE users
        SET Money = 0
        WHERE user_id = ?
    ''', (user_id,))

    con.commit()
    con.close()

def get_user(user_id):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
    return cur.fetchone()


def add_withdrawal(user_id: int, payment_method: str, payment_sum: int):
    """Yangi withdrawal yozuvi qo'shish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('''
        INSERT INTO Withdrawals (user_id, payment_method, pyment_sum)
        VALUES (?, ?, ?)
    ''', (user_id, payment_method, payment_sum))
    con.commit()
    con.close()


def get_withdrawals(user_id: int = None):
    """Barcha yoki ma'lum userning withdrawal yozuvlarini olish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    if user_id:
        cur.execute("SELECT * FROM Withdrawals WHERE user_id=?", (user_id,))
    else:
        cur.execute("SELECT * FROM Withdrawals")

    rows = cur.fetchall()
    con.close()
    return rows


def remove_withdrawal(withdrawal_id: int):
    """Withdrawal yozuvini id bo'yicha o'chirish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("DELETE FROM Withdrawals WHERE id=?", (withdrawal_id,))
    con.commit()
    con.close()
def get_withdrawals_metod_money(user_id: int):
    """Foydalanuvchining barcha withdrawal summasini olish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT SUM(pyment_sum) FROM Withdrawals WHERE user_id=?", (user_id,))
    row = cur.fetchone()
    con.close()
    return row[0] if row and row[0] is not None else 0


def get_money(user_id: int):
    """Foydalanuvchi balansini olish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT Money FROM users WHERE user_id=?", (user_id,))
    row = cur.fetchone()
    con.close()
    return row[0] if row else 0

def get_referal_count(user_id):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM users WHERE referral_id = ?", (user_id,))
    count = cur.fetchone()[0]
    con.close()
    return count


def remove_money(user_id: int, amount: float):
    """Foydalanuvchidan balansdan pul ayirish"""
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('''
        UPDATE users
        SET Money = CASE 
            WHEN Money >= ? THEN Money - ?
            ELSE Money
        END
        WHERE user_id = ?
    ''', (amount, amount, user_id))
    con.commit()
    con.close()


def withdraw_user_money(user_id: int, payment_method: str):
    """
    Foydalanuvchining balansini Withdrawals jadvaliga o'tkazadi
    va users jadvalidagi Money ni 0 qiladi
    """
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    # 1-qadam: userning money sini olamiz
    cur.execute("SELECT Money FROM users WHERE user_id=?", (user_id,))
    row = cur.fetchone()

    if not row or row[0] <= 0:
        con.close()
        return False  # balans yo'q yoki 0 bo'lsa hech narsa qilmaymiz

    money = row[0]

    # 2-qadam: Withdrawals jadvaliga yozamiz
    cur.execute('''
        INSERT INTO Withdrawals (user_id, payment_method, pyment_sum)
        VALUES (?, ?, ?)
    ''', (user_id, payment_method, money))

    # 3-qadam: users jadvalidagi Money ni 0 qilamiz
    cur.execute("UPDATE users SET Money=0 WHERE user_id=?", (user_id,))

    con.commit()
    con.close()
    return True



def get_blocked_users() -> int:
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM users WHERE is_blocked = 1")
    row = cur.fetchone()
    con.close()
    if row is None:
        return 0
    return row[0]


def get_chatid_all():
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute("SELECT chat_id FROM users")
    rows = cur.fetchall()
    con.close()
    
        
    return rows

def get_withdrawals_list(db_path: str = DB_NAME):
    """
    Withdrawals jadvalidagi barcha yozuvlarni qaytaradi:
    Har bir satrda: user_id, payment_method, pyment_sum
    """
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT user_id, payment_method, pyment_sum 
            FROM Withdrawals
        """)
        rows = cur.fetchall()

        results = []
        for user_id, method, summ in rows:
            results.append({
                "user_id": user_id,
                "payment_method": method,
                "sum": summ
            })
        return results
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
    print("✅ Database yaratildi va jadvallar tayyor!")