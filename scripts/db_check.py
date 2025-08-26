import sqlite3
from pprint import pprint

DB_PATH = "../data.db"  # путь до БД


def main():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    print("=== Последние 10 кликов ===")
    rows = cur.execute("""
        SELECT c.id, l.short_code, c.ts, c.ip, c.referrer, c.user_agent
        FROM clickevent c
        JOIN link l ON l.id = c.link_id
        ORDER BY c.id DESC
        LIMIT 10
    """).fetchall()
    for r in rows:
        pprint(dict(r))

    # берём последний link_id для примера
    link_row = cur.execute("SELECT id FROM link ORDER BY id DESC LIMIT 1").fetchone()
    if link_row:
        link_id = link_row["id"]

        print(f"\n=== Сводка по link_id={link_id} ===")
        summary = cur.execute("""
            SELECT COUNT(*) as clicks, COUNT(DISTINCT ip) as unique_ips
            FROM clickevent WHERE link_id = ?
        """, (link_id,)).fetchone()
        pprint(dict(summary))

        print("\n=== По дням ===")
        by_day = cur.execute("""
            SELECT DATE(ts) as day, COUNT(*) clicks, COUNT(DISTINCT ip) unique_ips
            FROM clickevent
            WHERE link_id = ?
            GROUP BY DATE(ts)
            ORDER BY day DESC
        """, (link_id,)).fetchall()
        for r in by_day:
            pprint(dict(r))

        print("\n=== Топ рефереров ===")
        top_ref = cur.execute("""
            SELECT COALESCE(referrer,'(none)') as ref, COUNT(*) cnt
            FROM clickevent
            WHERE link_id = ?
            GROUP BY ref
            ORDER BY cnt DESC
            LIMIT 10
        """, (link_id,)).fetchall()
        for r in top_ref:
            pprint(dict(r))

    else:
        print("Ссылок пока нет в базе.")

    con.close()


if __name__ == "__main__":
    main()
