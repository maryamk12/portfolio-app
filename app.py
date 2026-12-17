from flask import Flask, render_template

app = Flask(__name__)

# Change these to your own details
NAME = "Maryam Khalid"
TAGLINE = "Computer Science student learning cloud and DevOps"
PROJECTS = [
    {"title": "Portfolio website", "about": "Built with Flask and deployed on Azure."},
    {"title": "CI/CD pipeline", "about": "Deploys automatically using GitHub Actions."},
]


@app.route("/")
def home():
    return render_template("home.html", name=NAME, tagline=TAGLINE)


@app.route("/projects")
def projects():
    return render_template("projects.html", name=NAME, projects=PROJECTS)


if __name__ == "__main__":
    app.run(debug=True)
