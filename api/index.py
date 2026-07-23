from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Flask App</h1>
    <p>Welcome to our Flask Team Project</p>
    """

@app.route("/leader")
def leader():
    return """
    <h2>Leader Branch</h2>
    <p>Updated by Team Leader</p>
    """

@app.route("/member")
def member():
    return """
    <h2>Member Branch</h2>
    <p>Updated by Team Member</p>
    """

# Vercel requires a top-level app variable