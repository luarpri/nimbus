import datetime
import os
import yaml

import log
from rfeed import *

def generatefeed():
    with open("../.nimbus/conf.yaml", "r", encoding="utf-8") as file:
        content = yaml.load(file, Loader=yaml.FullLoader)

    feed = Feed(
        title = content.get("title"),
        link = content.get("url"),
        description = content.get("description"),
        language = content.get("language"),
        lastBuildDate = datetime.datetime.now(),
    )
    os.chdir('../')
    if not os.path.exists("out"):
        os.mkdir("out")
    os.chdir("out")
    with open("feed.xml", "w") as f:
        f.write(feed.rss())
