import re
from flask import *

app = Flask(__name__)

def validate(email):
    pattern = r'^[a-zA-Z0-9._/+-] +@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern,email)
     
@app.route("/student",methods=["POST"])
def adds():
    data = request.get_json()
    name = data['name']
    email = data['email']
    if not name and not email:
        return jsonify({"message":"cant be empty"})

    if not validate(email):
        return jsonify({"message":"email cant be in wrong format"})
    return jsonify({"message":"accepeted"})

 if __name__ == '__main__":
     app.run(debug = True)
    
