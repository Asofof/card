from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>Скучаю</title>
<style>
    body {
        background: black;
        color: white;
        font-family: Arial, sans-serif;
        text-align: center;
        padding-top: 100px;
        font-size: 28px;
    }
    .frame {
        font-size: 32px;
        margin-top: 20px;
    }
</style>
</head>
<body>
    <h1>Я скучаю по тебе ❤️</h1>
    <div id="frame" class="frame">Очень 🤍</div>

<script>
const frames = [
    "Очень 🤍 💫",
    "Сильно 🫶 ✨",
    "Каждый день  💞",
    "Я рядом  🫂 "
];
let i = 0;
function showFrame() {
    document.getElementById("frame").innerText = frames[i];
    i = (i + 1) % frames.length;
}
setInterval(showFrame, 1500);  // смена каждые 1.5 секунды
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

