from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>LAB 5 Azure</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 80px;">
            <h1>LAB 5 - Microsoft Azure App Service</h1>
            <h2>Triển khai ứng dụng web cơ bản lên Azure</h2>
            <p>Sinh viên: Hoàng Thị Lệ Quyên</p>
            <p>Ứng dụng Flask đã được deploy thành công lên Azure App Service.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run()