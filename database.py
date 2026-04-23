import sqlite3


class DatabaseManager:
    """Quản lý kết nối và thao tác với SQLite database."""

    def __init__(self, db_name="game_data.db"):
        self.db_name = db_name
        self.connection = None
        self.cursor = None

    def connect(self):
        self.connection = sqlite3.connect(self.db_name)
        self.cursor = self.connection.cursor()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
            self.cursor = None

    def create_table(self):
        """Tạo bảng scores và settings nếu chưa tồn tại."""
        self.connect()
        
        # Tạo bảng scores
        sql = """
        CREATE TABLE IF NOT EXISTS scores (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT NOT NULL,
            score     INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        self.cursor.execute(sql)
        
        # Tạo bảng settings cho cài đặt game
        sql_settings = """
        CREATE TABLE IF NOT EXISTS settings (
            key   TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
        """
        self.cursor.execute(sql_settings)
        
        # Thêm các giá trị mặc định nếu chưa có
        self.cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ("sound_enabled", "1"))
        self.cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ("sound_volume", "0.7"))
        self.cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ("player_name", "Player"))
        
        self.connection.commit()
        self.close()

    def add_score(self, name, score):
        """Thêm một bản ghi điểm mới vào database."""
        self.connect()
        sql = "INSERT INTO scores (name, score) VALUES (?, ?)"
        self.cursor.execute(sql, (name, score))
        self.connection.commit()
        self.close()
        print(f"[DB] Đã lưu: {name} – {score} điểm")

    def get_top_scores(self, limit=5):
        """Lấy top N điểm cao nhất. Trả về list các tuple (name, score)."""
        self.connect()
        sql = "SELECT name, score FROM scores ORDER BY score DESC LIMIT ?"
        self.cursor.execute(sql, (limit,))
        rows = self.cursor.fetchall()
        self.close()
        return rows  # Ví dụ: [('Batman', 500), ('Superman', 300)]

    # ===============================
    # SOUND SETTINGS MANAGEMENT
    # ===============================
    def get_sound_enabled(self):
        """Lấy trạng thái bật/tắt âm thanh. Trả về True hoặc False."""
        self.connect()
        sql = "SELECT value FROM settings WHERE key = 'sound_enabled'"
        self.cursor.execute(sql)
        result = self.cursor.fetchone()
        self.close()
        
        if result:
            return result[0] == "1"
        return True  # Mặc định bật

    def set_sound_enabled(self, enabled):
        """Đặt trạng thái bật/tắt âm thanh."""
        self.connect()
        value = "1" if enabled else "0"
        sql = "UPDATE settings SET value = ? WHERE key = 'sound_enabled'"
        self.cursor.execute(sql, (value,))
        self.connection.commit()
        self.close()

    def get_sound_volume(self):
        """Lấy mức âm lượng (0.0 - 1.0). Trả về float."""
        self.connect()
        sql = "SELECT value FROM settings WHERE key = 'sound_volume'"
        self.cursor.execute(sql)
        result = self.cursor.fetchone()
        self.close()
        
        if result:
            try:
                return float(result[0])
            except (ValueError, TypeError):
                return 0.7
        return 0.7  # Mặc định 70%

    def set_sound_volume(self, volume):
        """Đặt mức âm lượng (0.0 - 1.0)."""
        self.connect()
        value = str(max(0.0, min(1.0, float(volume))))
        sql = "UPDATE settings SET value = ? WHERE key = 'sound_volume'"
        self.cursor.execute(sql, (value,))
        self.connection.commit()
        self.close()

    # ===============================
    # PLAYER NAME MANAGEMENT
    # ===============================
    def get_player_name(self):
        """Lấy tên người chơi. Trả về string hoặc "Player" nếu chưa đặt."""
        self.connect()
        sql = "SELECT value FROM settings WHERE key = 'player_name'"
        self.cursor.execute(sql)
        result = self.cursor.fetchone()
        self.close()
        
        if result and result[0]:
            return result[0]
        return "Player"  # Mặc định
    
    def set_player_name(self, name):
        """Đặt tên người chơi."""
        self.connect()
        name = str(name).strip()[:20]  # Giới hạn 20 ký tự
        sql = "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)"
        self.cursor.execute(sql, ("player_name", name))
        self.connection.commit()
        self.close()

