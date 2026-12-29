# if someone is editing this, just let you know that this code is absolutely ASS, viewer discretion is adviced (:
import yaml
import os
from os import listdir
from os.path import isfile, join
import sys
import rss

import log

from markdown2 import markdown
	
def write(file2): #undertale ass code over here
	all_posts = [f for f in listdir(file2)]
	file_nmbr = file2 + "/" + all_posts[0]

	result = parse(file_nmbr)
	os.chdir("../")
	if not os.path.exists("out"):
		os.mkdir("out")
	os.chdir("out")
	if not os.path.exists("posts"):
		os.mkdir("posts")
	os.chdir("posts")

	with open(file_nmbr, 'r') as file3:
		text_raw = markdown(file3.read(), extras=['metadata'])

	slug = text_raw.metadata['slug']

	with open(slug + ".html", "w") as f:
		f.write(result)

def parse(file2): # parse func begins here

	#print(os.getcwd())
	os.chdir("../.nimbus")
	with open("conf.yaml", "r", encoding="utf-8") as file:
		content = yaml.load(file, Loader=yaml.FullLoader)

	with open(file2, 'r') as file3:
		text_raw = markdown(file3.read(), extras=['metadata'])

	title_md = text_raw.metadata['title']
	title = content['title']
	description = content['description']
	summary = text_raw.metadata['summary']
	date = text_raw.metadata['date']
	author_md = text_raw.metadata['author']
	author = content['author']
	slug = text_raw.metadata['slug']

	os.chdir("../")
	os.chdir("nimbus")
	os.chdir(os.getcwd() + "/styles")

	d = open(content.get("style") + ".css")
	style = d.read()


	text_list= text_raw.splitlines()
	# print(text_list) debug thing

	css = """body {
	background-color: var(--bg-color);
	color: var(--text-color);
	font-family: sans-serif;
	margin: 0;
	padding: 2rem;
	}

	h1, h2, h3, h4, h5, h6, a {
	color: var(--accent-color);
	}

	.card {
	background-color: var(--card-bg);
	padding: 1.5rem;
	border-radius: 8px;
	}
"""

	header = f"""<html> 
	<head>
	<title>{title_md} - {title}</title>
	<meta charset="UTF-8">
  	<meta name="description" content="{description}">
	<meta name="author" content="{author}">
	<meta name="viewport" content="width=device-width, initial-scale=1.0">
	<style>
	{style}
	{css}
	</style>
	</head>
	<body>
	<h1>{title_md}</h1>
	<h5>{summary}</h5>
	<p>Written on: {date}</p>
	<hr /> 
	<div class="main-div">
"""
	footer = f"""
	<footer>
		<hr />
		<p>Made by {author}</p>
	</div>
	</body> 
	</html>"""

	html = header + text_raw + footer
	if content['rss'] == 'true':
	  rss.generatefeed(content)
	log.info("Done!")
	return html
	write.write()
	# parse func ends here