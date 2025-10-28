import requests

api_key="a050003fed4e41779ad67768caee6a42"

url=("https://newsapi.org/v2/everything?q=Tesla&"
     "sortBy=popularity&apiKey=")+api_key

#make request

#Get dictionary with data
request=requests.get(url)
content=request.json()

#acces the article title and descriptions
for article in content["articles"]:
    print(article["title"])
    print(article["description"])