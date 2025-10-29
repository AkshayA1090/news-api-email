import datetime

import requests
import send_email

api_key="a050003fed4e41779ad67768caee6a42"
topic="Tesla"
url=("https://newsapi.org/v2/everything?"
     f"q={topic}"
     "&sortBy=popularity&apiKey=")+api_key+"&language=en"

#make request

#Get dictionary with data
request=requests.get(url)
content=request.json()

#acces the article title and descriptions
body=""
for article in content["articles"][:20]:
    if article["title"] is not None and article["description"] is not None:
        body=(body
              + article["title"]+"\n"
              + article["description"]+2*"\n"
              + article["url"]+"\n")

body=body.encode("utf8")
send_email.send_email(message=body)