from flask import Flask, render_template, request
from tools.ping import run_ping
from tools.dns import dns_lookup

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        tool = request.form["tool"]
        target = request.form["target"]

        if tool == "ping":
            result = run_ping(target)
        elif tool == "dns":
            result = dns_lookup(target)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)