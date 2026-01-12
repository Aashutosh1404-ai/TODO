"""from app import app, mysql
from werkzeug.security import generate_password_hash

with app.app_context():
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, password FROM users")
    users = cur.fetchall()

    for uid, pw in users:
        hashed = generate_password_hash(pw)
        cur.execute("UPDATE users SET password=%s WHERE id=%s", (hashed, uid))

    mysql.connection.commit()
    cur.close()

print("All user passwords successfully hashed.")"""
