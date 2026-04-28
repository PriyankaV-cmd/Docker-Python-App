from flask import Flask, request, redirect, url_for, session
import redis

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Connect to Redis (host = service name in docker-compose)
r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route("/")
def home():
    return "<h1>Welcome to Priyanka’s Food Vlog!</h1><p><a href='/login'>Login</a> | <a href='/signup'>Signup</a></p>"

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        r.set(username, password)  # store in Redis
        return redirect(url_for("login"))
    return '''
        <form method="post">
            Username: <input name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Signup">
        </form>
    '''

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        stored_pw = r.get(username)
        if stored_pw == password:
            session["user"] = username
            return redirect(url_for("dashboard"))
        return "Invalid credentials!"
    return '''
        <form method="post">
            Username: <input name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return f"<h2>Hello {session['user']}! Welcome to your food vlog dashboard 🍲</h2>"
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
