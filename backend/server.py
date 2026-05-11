from werkzeug.debug import console
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

file_users = "users.json"

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "yns123" 
jwt = JWTManager(app)
CORS(app)

@app.route('/api/login', methods=['POST'])
def login_user():
    email = request.json['email']
    password = request.json['password']

    with open(file_users, "r") as f:
        users = json.load(f)
    

    for user in users:
        if user['email'] == email and user['password'] == password:
            access_token = create_access_token(identity=email)
            return jsonify({"message": "User logged in successfully", "id": user['id'], "token": access_token}), 200
             

    return jsonify({"message": "Invalid credentials"}), 401

@app.route('/api/register', methods=['POST'])
def register_user():
    name = request.json['name']
    email = request.json['email']
    password = request.json['password']

    with open(file_users, "r") as f:
        users = json.load(f)
    

    new_user = {
        "id": str(len(users) + 1),
        "name": name,
        "email": email,
        "password": password,
        "posts":[]
    }

    users.append(new_user)

    with open(file_users, "w") as f:
        json.dump(users, f)
        
    return jsonify({"message": "User registered successfully", "id": new_user['id']}), 201


@app.route('/api/create-post', methods=['POST'])
def create_post():
    user_id = request.json['user_id']
    title = request.json['title']
    content = request.json['content']

    with open(file_users, "r") as f:
        users = json.load(f)
    

    for user in users:
        if user['id'] == user_id:
            new_post = {
                "id": str(len(user['posts']) + 1),
                "title": title,
                "content": content
            }
            user['posts'].append(new_post)
            break

    with open(file_users, "w") as f:
        json.dump(users, f)
        
    return jsonify({"message": "Post created successfully", "id": new_post['id']}), 201



@app.route('/api/user', methods=['POST'])
def get_user():
    userid = request.json['userid']
    with open(file_users, "r") as f:
        users = json.load(f)
    for user in users:
        if user['id'] == userid:
            return jsonify(user), 200
    return jsonify({"message": "User not found"}), 404
    

if __name__ == '__main__':
    app.run(debug=True, port=5000)
