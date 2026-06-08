from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        username = request.form["username"]
        message = request.form["message"]
        with open("pesan.txt","a",encoding="utf-8") as file:
            file.write(
                f"Nama : {username}\n"
            )
            file.write(
                f"Pesan : {message}\n"
            )
            file.write(
                "================\n"
            )
    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug=True)