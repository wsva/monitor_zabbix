# coding=utf-8
import re
import sys
import platform

UpdateFileURL = "http://__ReplaceWithServerIP__/agent/Linux/update.py"

InstallPath = {
    "Windows": "C:\\zagent\\",
    "Linux": "/usr/local/zagent/",
    "AIX": "/usr/local/zagent/",
}

try:
    content = ""
    if sys.version_info < (3, 0):
        import urllib2
        content = urllib2.urlopen(UpdateFileURL).read()
    else:
        import urllib
        content = urllib.request.urlopen(UpdateFileURL).read()
    if isinstance(content, bytes):
        content = content.decode("utf-8", "ignore")
    if re.search("404" + " Not " + "Found", content):
        print("update update.py error")
    with open(InstallPath[platform.system()] + "update.py", "w") as f:
        f.write(content)
    print("update.py updated")
except:
    print("update update.py error")