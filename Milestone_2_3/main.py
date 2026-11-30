"""Start the Campus Pharmacy desktop application: python main.py"""
from pharmacy.bootstrap import build_services
from pharmacy.config import DB_PATH
from pharmacy.persistence.database import Database
from pharmacy.ui.app import MainWindow


def main() -> None:
    db = Database(DB_PATH)
    db.create_schema()                      # safe to repeat: tables are created only if missing
    # First run: load the fictional sample data so the screens are not empty.
    if db.conn.execute("SELECT COUNT(*) FROM branches").fetchone()[0] == 0:
        db.load_seed()
    app = MainWindow(build_services(db))
    app.mainloop()
    db.close()


if __name__ == "__main__":
    main()
