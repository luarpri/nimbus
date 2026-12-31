# if someone is editing this, just let you know that this code is absolutely ASS, viewer discretion is adviced (:
import yaml
import os
from datetime import datetime
from os import listdir
from os.path import isfile, join
import sys
import rss
import pathlib
import shutil

import log

from markdown2 import markdown

article_list_old = []
	
def parse(file2): 

	os.chdir(file2)
	os.chdir("../.nimbus")
	with open("conf.yaml", "r", encoding="utf-8") as file:
		config = yaml.load(file, Loader=yaml.FullLoader)

	POSTS = {}

	for markdown_post in os.listdir(file2):
		file_path = os.path.join(file2, markdown_post)

		with open(file_path, 'r') as file:
			POSTS[markdown_post] = markdown(file.read(), extras=['metadata'])

	POSTS = {
		post: POSTS[post] for post in sorted(POSTS, key=lambda post: datetime.strptime(POSTS[post].metadata['date'], '%Y-%m-%d'), reverse=True)
	}
	
	for post in POSTS:

		post_metadata = POSTS[post].metadata

		title_post = post_metadata['title']
		title = config['title']
		description = config['description']
		date = post_metadata['date']
		author_post = post_metadata['author']
		author = config['author']
		url = config['url']
		slug = post_metadata['slug']
		summary = post_metadata['summary']

		os.chdir(os.path.dirname(os.path.realpath(__file__)))
		os.chdir("../")
		os.chdir(os.getcwd() + "/styles")

		d = open(config.get("style") + ".css")
		style = d.read()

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
		<title>{title_post} - {title}</title>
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
		<h1>{title_post}</h1>
		<h5>{summary}</h5>
		<p>Written on: {date}</p>
		<hr /> 
		<div class="main-div">
	"""
		footer = f"""
		<footer>
			<hr />
			<p>Made by {author_post}</p>
		</div>
		</body> 
		</html>"""

		html = header + POSTS[post] + footer
		if config['rss'] == 'true':
			rss.generatefeed(config, POSTS[post], config, title, url, description, post_metadata)

		os.chdir('../')
		if not os.path.exists("out"):
			os.mkdir("out")
		os.chdir("out")
		if not os.path.exists("posts"):
			os.mkdir("posts")
		os.chdir("posts")
		with open(slug + ".html", "w") as f:
			f.write(html)
			log.info("Done building article " + slug + " (" + title + ")")
		generate_index(css, style, post_metadata, config)

def generate_index(css, style, post_metadata, config):

		title_post = post_metadata['title']
		title = config['title']
		description = config['description']
		date = post_metadata['date']
		author_post = post_metadata['author']
		author = config['author']
		slug = post_metadata['slug']
		summary = post_metadata['summary']

		article = f"""
		<a href="posts/{slug}.html"><h3>{title_post}</h3></a>
		<small>{summary}</small>"""

		article_list_old.append(article)
		article_list = ' '.join([str(s) for s in article_list_old])

		header = f"""<html> 
		<head>
		<title>{title}</title>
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
		<h1>{title}</h1>
		<h5>{description}</h5>
		<hr /> 
		<div class="main-div">
		{article_list}
	"""
		footer = f"""
		<footer>
			<hr />
			<p>Made by {author}</p>
		</div>
		</body> 
		</html>"""

		html = header + footer

		os.chdir("../")
		with open("index.html", "w") as f:
			f.write(html)