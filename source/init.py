import yaml
import os
import shutil

import log

def init():

  info_default = {
    "title": "Nimbus",
    "description": "Your Nimbus Webpage!",
    "url": "https://example.com",
    "author": "nimbusfan123",
    "style": "catppuccin-mocha",
    "language": "es-es",
    "rss": "true",
  }


  if os.path.isdir("../.nimbus"):
    print("WARNING: folder '.nimbus' exists. re-initing...")
    shutil.rmtree("../.nimbus")
    init()
  else:
    os.mkdir("../.nimbus")
    os.chdir("../.nimbus")
    with open("conf.yaml", "w") as f:
        yaml.safe_dump(info_default, f, sort_keys=False)
    log.info("Done! Config files can be found at .nimbus/ (:")
