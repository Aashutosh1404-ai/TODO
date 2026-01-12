from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Welcome@2025'
app.config['MYSQL_DB'] = 'todo_app'

mysql = MySQL(app)
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    cur = mysql.connection.cursor()
    cur.execute("SELECT id FROM users WHERE username=%s AND password=%s",
                (data["username"], data["password"]))
    user = cur.fetchone()
    cur.close()
    return jsonify({"success": bool(user), "user_id": user[0] if user else None,"username": data["username"] if user else None})

@app.route("/tasks", methods=["POST"])
def add_task():
    d = request.json
    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO tasks (user_id,name,status,category,task_date)
        VALUES (%s,%s,%s,%s,%s)
    """, (d["user_id"], d["name"], d["status"], d["category"], d["task_date"]))
    mysql.connection.commit()
    cur.close()
    return jsonify({"success": True})

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
    mysql.connection.commit()
    cur.close()
    return jsonify({"success": True})

@app.route("/tasks/status", methods=["PUT"])
def update_status():
    d = request.json
    cur = mysql.connection.cursor()
    cur.execute("UPDATE tasks SET status=%s WHERE id=%s", (d["status"], d["id"]))
    mysql.connection.commit()
    cur.close()
    return jsonify({"success": True})

@app.route("/tasks/<int:uid>")
def get_tasks(uid):
    date = request.args.get("date")
    cur = mysql.connection.cursor()
    if date:
        cur.execute("""
            SELECT id,name,status,category,task_date
            FROM tasks WHERE user_id=%s AND task_date=%s
        """, (uid, date))
    else:
        cur.execute("""
            SELECT id,name,status,category,task_date
            FROM tasks WHERE user_id=%s
        """, (uid,))
    data = cur.fetchall()
    cur.close()
    return jsonify(data)

if __name__ == "__main__":
    app.run(port=8082, debug=True)