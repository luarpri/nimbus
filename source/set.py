import yaml
import sys

import log

def set(option, value):
	with open('../.nimbus/conf.yaml') as file:
		infojson = yaml.safe_load(file)
		infojson[option] = value
	with open('../.nimbus/conf.yaml', 'w') as f:
		if option == 'author' or option == 'description' or option == 'title' or option == 'language' or option == 'style' or option == 'url' or option == 'rss': # FIXME: im sure theres a better way to do this
			yaml.dump(infojson, f)
			log.info('Done!')
		else:
			log.error(f'{option} is not a valid option')