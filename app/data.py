from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

file_path = r'C:\Users\avram\OneDrive\Desktop\TRG Week 37\cvx.us.txt'
df = pd.read_csv(file_path, sep=None, engine='python', parse_dates=['Date'])
df_clean = df.drop(columns=['OpenInt'])

# Split into 3 periods
df1 = df_clean[(df_clean['Date'] >= '1970-01-02') & (df_clean['Date'] <= '1990-12-31')]
df2 = df_clean[(df_clean['Date'] >= '1991-01-01') & (df_clean['Date'] <= '2005-12-31')]
df3 = df_clean[(df_clean['Date'] >= '2006-01-01') & (df_clean['Date'] <= '2017-11-10')]

@app.route('/')
def show_dataframe():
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

@app.route('/df1_summary')
def df1_summary():
    summary_stats = df1.describe().to_html(classes='table table-bordered', index=True)
    missing_values = df1.isnull().sum().to_frame('Missing Values').to_html(classes='table table-bordered', index=True)
    date_range = f"{df1['Date'].min().date()} to {df1['Date'].max().date()}"
    avg_close = df1['Close'].mean()
    max_volume = df1['Volume'].max()
    correlations = df1.corr().to_html(classes='table table-bordered', index=True)

    return render_template_string("""
        <html>
        <head>
            <title>df1 Summary Statistics</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>df1 (1970-1990) Summary Statistics</h2>
                <h4>Date Range:</h4>
                <p>{{ date_range }}</p>
                <h4>Missing Values:</h4>
                {{ missing_values|safe }}
                <h4>Summary Statistics:</h4>
                {{ summary_stats|safe }}
                <h4>Average Close Price:</h4>
                <p>{{ avg_close }}</p>
                <h4>Maximum Volume:</h4>
                <p>{{ max_volume }}</p>
                <h4>Correlation Matrix:</h4>
                {{ correlations|safe }}
            </div>
        </body>
        </html>
    """, summary_stats=summary_stats, missing_values=missing_values, date_range=date_range,
       avg_close=round(avg_close, 2), max_volume=int(max_volume), correlations=correlations)


@app.route('/df2_summary')
def df2_summary():
    summary_stats = df2.describe().to_html(classes='table table-bordered', index=True)
    missing_values = df2.isnull().sum().to_frame('Missing Values').to_html(classes='table table-bordered', index=True)
    date_range = f"{df2['Date'].min().date()} to {df2['Date'].max().date()}"
    avg_close = df2['Close'].mean()
    max_volume = df2['Volume'].max()
    correlations = df2.corr().to_html(classes='table table-bordered', index=True)

    return render_template_string("""
        <html>
        <head>
            <title>df2 Summary Statistics</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>df2 (1991-2005) Summary Statistics</h2>
                <h4>Date Range:</h4>
                <p>{{ date_range }}</p>
                <h4>Missing Values:</h4>
                {{ missing_values|safe }}
                <h4>Summary Statistics:</h4>
                {{ summary_stats|safe }}
                <h4>Average Close Price:</h4>
                <p>{{ avg_close }}</p>
                <h4>Maximum Volume:</h4>
                <p>{{ max_volume }}</p>
                <h4>Correlation Matrix:</h4>
                {{ correlations|safe }}
            </div>
        </body>
        </html>
    """, summary_stats=summary_stats, missing_values=missing_values, date_range=date_range,
       avg_close=round(avg_close, 2), max_volume=int(max_volume), correlations=correlations)


@app.route('/df3_summary')
def df3_summary():
    summary_stats = df3.describe().to_html(classes='table table-bordered', index=True)
    missing_values = df3.isnull().sum().to_frame('Missing Values').to_html(classes='table table-bordered', index=True)
    date_range = f"{df3['Date'].min().date()} to {df3['Date'].max().date()}"
    avg_close = df3['Close'].mean()
    max_volume = df3['Volume'].max()
    correlations = df3.corr().to_html(classes='table table-bordered', index=True)

    return render_template_string("""
        <html>
        <head>
            <title>df3 Summary Statistics</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>df3 (2006-2017) Summary Statistics</h2>
                <h4>Date Range:</h4>
                <p>{{ date_range }}</p>
                <h4>Missing Values:</h4>
                {{ missing_values|safe }}
                <h4>Summary Statistics:</h4>
                {{ summary_stats|safe }}
                <h4>Average Close Price:</h4>
                <p>{{ avg_close }}</p>
                <h4>Maximum Volume:</h4>
                <p>{{ max_volume }}</p>
                <h4>Correlation Matrix:</h4>
                {{ correlations|safe }}
            </div>
        </body>
        </html>
    """, summary_stats=summary_stats, missing_values=missing_values, date_range=date_range,
       avg_close=round(avg_close, 2), max_volume=int(max_volume), correlations=correlations)

@app.route('/compare_stats')
def compare_stats():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import io
    import base64

    stats = {
        'Period': ['1970-1990', '1991-2005', '2006-2017'],
        'Avg Close': [df1['Close'].mean(), df2['Close'].mean(), df3['Close'].mean()],
        'Max Volume': [df1['Volume'].max(), df2['Volume'].max(), df3['Volume'].max()],
        'Std Close': [df1['Close'].std(), df2['Close'].std(), df3['Close'].std()]
    }
    stats_df = pd.DataFrame(stats)

    fig, ax = plt.subplots(figsize=(8, 5))
    stats_df.plot(x='Period', y=['Avg Close', 'Max Volume', 'Std Close'], kind='bar', ax=ax)
    plt.title('Comparison of Main Statistics Across Periods')
    plt.ylabel('Value')
    plt.xticks(rotation=0)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
    plt.close(fig)

    return render_template_string("""
        <html>
        <head>
            <title>Compare Main Statistics</title>
            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        </head>
        <body>
            <div class="container mt-4">
                <h2>Comparison of Main Statistics (df1, df2, df3)</h2>
                <img src="data:image/png;base64,{{ img_base64 }}" class="img-fluid"/>
            </div>
        </body>
        </html>
    """, img_base64=img_base64)


if __name__ == '__main__':
    app.run(debug=True)