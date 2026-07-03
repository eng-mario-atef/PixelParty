from flask import Flask, request, render_template, jsonify
from generate_image import generate_image_
from generate_music import generate_digits, generate_music_



app = Flask(__name__, static_folder="static")

@app.route("/")
def home():
    return render_template("index.html")



@app.route("/generate_image", methods=["GET", "POST"])
def generate_image():
    if request.method == "POST":
        button = request.form["Ibtn"]
        image = generate_image_(button)
        return jsonify({"image": image})
    
    return home()
    
@app.route("/generate_music", methods=["GET", "POST"])
def generate_music():
    if request.method == "POST":
        button = request.form["Mbtn"]
        print("Here music", button)
        music = generate_music_(button)
        return jsonify({"music": music})
    
    return home()

@app.route('/key_pressed', methods=["Get", "POST"])
def key_pressed():
    key = request.form.get('key')  # Get the pressed key
    print(int(key))
    generate_digits(int(key))
    return jsonify({"url_wav": "../static/samples/generated/0.wav", 
                    "number" : key})


if __name__ == "__main__":
    app.run(debug=True)
