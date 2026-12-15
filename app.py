
from flask import Flask, request, render_template_string
from database import init_db, record_event

app = Flask(__name__)

init_db()

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Administrator Portal</title>
    <style>
        body {
            background: #101827;
            color: white;
            font-family: Arial;
            display: grid;
            place-items: center;
            height: 100vh;
        }

        .login {
            background: #1f2937;
            padding: 30px;
            border-radius: 12px;
            width: 320px;
        }

        input, button {
            width: 100%;
            padding: 12px;
            margin: 8px 0;
            box-sizing: border-box;
        }

        button {
            background: #2563eb;
            color: white;
            border: 0;
            cursor: pointer;
        }
    </style>
</head>

<body>
<div class="login">
    <h2>Administrator Portal</h2>

    <form method="POST" action="/login">
        <input name="username"
               placeholder="Username" required>

        <input name="password"
               type="password"
               placeholder="Password" required>

        <button type="submit">Login</button>
    </form>

    <p>Training demonstration environment</p>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():

    record_event(
        event_type="decoy_page_view",
        source_ip=request.remote_addr or "unknown",
        path="/",
        details="Decoy login page accessed"
    )

    return render_template_string(PAGE)


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")[:80]

    record_event(
        event_type="login_attempt",
        source_ip=request.remote_addr or "unknown",
        username=username,
        path="/login",
        details="Login attempt captured; password not stored"
    )

    return """
    <h2>Login unsuccessful</h2>
    <p>Training demonstration.</p>
    <a href="/">Return to login</a>
    """, 401


@app.route("/admin")
@app.route("/backup")
@app.route("/config")
def decoy_paths():

    record_event(
        event_type="suspicious_path",
        source_ip=request.remote_addr or "unknown",
        path=request.path,
        details="Monitored decoy path requested"
    )

    return "Not found", 404


@app.route("/health")
def health():
    return {
        "status": "ok",
        "service": "local-honeypot"
    }


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
