from google.cloud import bigquery
from flask import Flask, render_template_string

app = Flask(__name__)
client = bigquery.Client()

QUERY = """
SELECT
  rank,
  term,
  ROUND(AVG(score), 1) AS avg_score,
  MAX(refresh_date) AS refresh_date
FROM `bigquery-public-data.google_trends.top_terms`
WHERE refresh_date = (
  SELECT MAX(refresh_date) FROM `bigquery-public-data.google_trends.top_terms`
)
AND week = (
  SELECT MAX(week) FROM `bigquery-public-data.google_trends.top_terms`
)
GROUP BY rank, term
ORDER BY rank ASC
LIMIT 15
"""

@app.route("/")
def index():
    df = client.query(QUERY).to_dataframe()
    tabla_html = df.to_html(index=False, classes="table")
    return render_template_string("""
    <style>
      body { font-family: Arial, sans-serif; margin: 40px; background: #f8f9fa; }
      table { border-collapse: collapse; width: 650px; background: white; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
      th, td { border: 1px solid #dee2e6; padding: 10px 14px; text-align: left; }
      th { background-color: #1a73e8; color: white; }
      tr:nth-child(even) { background-color: #f1f3f4; }
    </style>
    <h2>Top 15 Tendencias de Búsqueda en Google (BigQuery Public Datasets)</h2>
    <p>Pipeline en vivo: Google Cloud BigQuery + Python (Flask) + Docker</p>
    {{ tabla | safe }}
    """, tabla=tabla_html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
