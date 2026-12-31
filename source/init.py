import yaml
import os
import shutil
import pathlib

import log

def init(folder):

  os.chdir(folder)

  info_default = {
    "title": "Nimbus",
    "description": "Your Nimbus Webpage!",
    "url": "https://example.com",
    "author": "nimbusfan123",
    "style": "catppuccin-mocha",
    "language": "en-us",
    "rss": True,
  }


  if os.path.isdir(".nimbus"):
    log.warning("folder '.nimbus' exists. re-initing...")
    shutil.rmtree(".nimbus")
    init(folder)
  else:
    os.mkdir(".nimbus")
    os.chdir(".nimbus")
    with open("conf.yaml", "w") as f:
        yaml.safe_dump(info_default, f, sort_keys=False)
    
    # copy the template post
    os.chdir(os.path.dirname(os.path.realpath(__file__)))
    shutil.copy("../template/index.md", folder + "/posts/")

    log.info("Done! Config files can be found at .nimbus/ (:")