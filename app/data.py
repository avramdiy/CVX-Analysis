from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

@app.route('/')
def show_dataframe():
    file_path = r'C:\Users\avram\OneDrive\Desktop\TRG Week 37\cvx.us.txt'
    df = pd.read_csv(file_path, sep=None, engine='python', parse_dates=['Date'])
    
    # Drop 'OpenInt' column
    df_clean = df.drop(columns=['OpenInt'])
    
    # Split into 3 periods
    df1 = df_clean[(df_clean['Date'] >= '1970-01-02') & (df_clean['Date'] <= '1990-12-31')]
    df2 = df_clean[(df_clean['Date'] >= '1991-01-01') & (df_clean['Date'] <= '2005-12-31')]
    df3 = df_clean[(df_clean['Date'] >= '2006-01-01') & (df_clean['Date'] <= '2017-11-10')]
    
    # Example: show first period
    html_table = df1.to_html(classes='table table-striped', index=False)
    return render_template_string("""
        <html>
        <head>
            <title>DataFrame Viewer</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>$CVX Chevron Dataframe (1970-1990)</h2>
                {{ table|safe }}
            </div>
        </body>
        </html>
    """, table=html_table)

if __name__ == '__main__':
    app.run(debug=True)