from flask import *
import sqlite3
import os

app = Flask(__name__)

database = os.path.join(os.path.dirname(__file__),"std.db")

def get_db():
    conn = sqlite3.connect(database)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/std",methods=["GET"])
def getting():
    conn = get_db()
    students = conn.execute("select * from students").fetchall()
    conn.commit()
    conn.close()
    r = []
    for i in students:
        r.append({"id":i["id"],
        "name": i["name"],
                  "email":i["email"],
                   "course":i["course"]
                   })
    return jsonify(r)

@app.route("/std",methods=["POST"])
def pst():
    data = request.get_json()
    name = data['name']
    email = data['email']
    course = data['course']
    conn = get_db()
    conn.execute("insert into students (name,email,course) values (?,?,?)",(name,email,course))
    conn.commit()
    conn.close()
    return jsonify({"message":"data added"})

@app.route("/std/<int:id>",methods=["DELETE"])
def dele(id):
    conn = get_db()
    conn.execute("delete from students where id=?",(id,))
    conn.commit()
    conn.close()
    return jsonify({"message":"data deleted"})

@app.route("/std/<int:id>",methods=['PUT'])
def putt(id):
    data = request.get_json()
    name = data['name']
    email = data['email']
    course = data['course']
    conn = get_db()
    conn.execute("update students set name=?, email=?, course=? where id=?",(name,email,course,id))
    conn.commit()
    conn.close()
    return jsonify({"message":"updated"})

    
if __name__ == '__main__':
    app.run(debug=True)

