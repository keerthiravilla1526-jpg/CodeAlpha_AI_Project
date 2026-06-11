from flask import Flask, request, jsonify, render_template_string
from deep_translator import GoogleTranslator

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Language Translation Tool</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f4f4;
            padding: 40px;
        }

        .container {
            width: 750px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0px 0px 10px gray;
        }

        h1 {
            text-align: center;
        }

        textarea {
            width: 100%;
            height: 120px;
            padding: 10px;
            font-size: 16px;
        }

        select {
            padding: 10px;
            margin: 10px;
        }

        button {
            padding: 10px 20px;
            margin: 10px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }

        #output {
            margin-top: 20px;
            border: 1px solid #ccc;
            padding: 15px;
            min-height: 60px;
            background: #f9f9f9;
        }
    </style>
</head>
<body>

<div class="container">

    <h1>🌍 AI Language Translation Tool</h1>

    <textarea id="text" placeholder="Enter text here"></textarea>

    <br>

    <select id="source">
        <option value="auto">Auto Detect</option>
        <option value="en">English</option>
        <option value="te">Telugu</option>
        <option value="ta">Tamil</option>
        <option value="hi">Hindi</option>
        <option value="fr">French</option>
        <option value="de">German</option>
    </select>

    <select id="target">
        <option value="en">English</option>
        <option value="te">Telugu</option>
        <option value="ta">Tamil</option>
        <option value="hi">Hindi</option>
        <option value="fr">French</option>
        <option value="de">German</option>
    </select>

    <br>

    <button onclick="translateText()">Translate</button>
    <button onclick="copyText()">Copy</button>

    <h3>Translated Text:</h3>

    <div id="output"></div>

</div>

<script>

async function translateText() {

    let text = document.getElementById("text").value;
    let source = document.getElementById("source").value;
    let target = document.getElementById("target").value;

    let response = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text,
            source: source,
            target: target
        })
    });

    let data = await response.json();

    document.getElementById("output").innerText =
        data.translated_text;
}

function copyText() {

    let text = document.getElementById("output").innerText;

    navigator.clipboard.writeText(text);

    alert("Copied Successfully!");
}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/translate", methods=["POST"])
def translate():

    data = request.get_json()

    text = data["text"]
    source = data["source"]
    target = data["target"]

    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    return jsonify({
        "translated_text": translated
    })

if __name__ == "__main__":
    app.run(debug=True)