from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

@app.route('/')
def show_dataframe():
    file_path = r'C:\Users\avram\OneDrive\Desktop\TRG Week 37\cvx.us.txt'
    df = pd.read_csv(file_path, sep=None, engine='python')  # Adjust sep if needed
    html_table = df.to_html(classes='table table-striped', index=False)
    return render_template_string("""
        <html>
        <head>
            <title>DataFrame Viewer</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>DataFrame from cvx.us.txt</h2>
                {{ table|safe }}
            </div>
        </body>
        </html>
    """, table=html_table)

if __name__ == '__main__':
    app.run(debug=True)