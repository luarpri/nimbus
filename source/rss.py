# this code is stolen, im sorry
import datetime
import os
import yaml
from datetime import datetime
from zoneinfo import ZoneInfo

import log
from lxml import etree as ET

def generatefeed(content, text_raw, config, title, url, description, post_metadata):

    title_post = post_metadata['title']
    description = post_metadata['summary']
    slug = post_metadata['slug']
    date = post_metadata['date']

    NS_CONTENT = "http://purl.org/rss/1.0/modules/content/"
    ET.register_namespace("content", NS_CONTENT)
    
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    
    site_link = url

    ET.SubElement(channel, "title").text = title
    ET.SubElement(channel, "link").text = site_link
    ET.SubElement(channel, "description").text = description
    item = ET.SubElement(channel, "item")
    ET.SubElement(item, "title").text = title_post
    ET.SubElement(item, "link").text = f"{url}/{slug}"
    ET.SubElement(item, "guid").text = f"{url}/{slug}"
    ET.SubElement(item, "description").text = description
        
    content_encoded = ET.SubElement(item, f"{{{NS_CONTENT}}}encoded")
    content_encoded.text = ET.CDATA(text_raw)

    pub_date = datetime.strptime(date, "%Y-%m-%d").replace(
        hour=9, minute=0, second=0, tzinfo=ZoneInfo("America/New_York")
    )
        
    ET.SubElement(item, "pubDate").text = pub_date.strftime(
        "%a, %d %b %Y %H:%M:%S %z"
    )

    tree = ET.ElementTree(rss)
    os.chdir('../')
    if not os.path.exists("out"):
        os.mkdir("out")
    os.chdir("out")

    output_path = os.getcwd() + "/" + "feed.xml"
    tree.write(output_path, encoding="utf-8", xml_declaration=True)