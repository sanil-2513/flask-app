from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Flask App</h1>
    <p>Main Flask Application</p>
    <p>Branch: Leader Branch</p>
    """

@app.route("/leader")
def leader():
    return """
    <h2>Updated by Team Leader</h2>
    <p>This page belongs to the leader branch.</p>
    """

@app.route("/member")
def member():
    return """
    <h2>Member Branch Placeholder</h2>
    <p>This route will be updated by the team member.</p>
    """

# Required for Vercel
app = app