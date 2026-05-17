from flask import Flask, render_template,request
from config import api_key
from newspaper import NewsPaper
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
@app.route("/search",methods=["POST"])
def search():
    query = request.form["query"]
    news=NewsPaper(query)
    news.fetch_news()
    articles=news.articles
    return render_template("results.html",articles=articles,query=query)
if __name__ == "__main__":
    app.run(debug=True)