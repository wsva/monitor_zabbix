# coding=utf-8
import os
import sys
import json
import re
import socket
import hashlib
import platform

ExecutableFileList = [
    "autostart.sh",
    "zagentd",
    "gm_web_service_soap",
    "gm_linux_service",
    "gm_oracle",
]

RedundantFileList = []


class Utils(object):
    @staticmethod
    def GetIP():
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip

    @staticmethod
    def GetWebContent(url):
        try:
            content = ""
            if sys.version_info < (3, 0):
                import urllib2

                content = urllib2.urlopen(url).read()
            else:
                import urllib

                content = urllib.request.urlopen(url).read()
            if isinstance(content, bytes):
                content = content.decode("utf-8", "ignore")
            if re.search("404" + " Not " + "Found", content):
                return ""
            return content
        except:
            return ""

    @staticmethod
    def WriteContentToFile(content, fullpathFilename):
        try:
            with open(fullpathFilename, "w") as f:
                f.write(content)
            return True
        except:
            return False

    @staticmethod
    def GetFileContent(fullpathFilename):
        if not os.path.exists(fullpathFilename):
            return ""
        with open(fullpathFilename, "r") as f:
            return f.read()

    @staticmethod
    def StopExecutable(filename):
        if platform.system() == "Windows":
            cmd = "taskkill /F /IM " + filename
            os.system(cmd)
        else:
            cmd = (
                """ps -ef | grep -v grep | grep """
                + filename
                + """ | awk '{printf $2}'"""
            )
            for line in os.popen(cmd).readlines():
                if re.search("\d+", line):
                    os.system("kill -9 " + line)

    @staticmethod
    def ChmodExecutable(installPath):
        if platform.system() == "Windows":
            return
        for f in ExecutableFileList:
            fullpathFilename = os.path.join(installPath, f)
            if os.path.isfile(fullpathFilename):
                os.system("chmod +x " + fullpathFilename)

    @staticmethod
    def RemoveRedundantFiles(installPath):
        for f in RedundantFileList:
            fullpathFilename = os.path.join(installPath, f)
            if os.path.isfile(fullpathFilename):
                os.remove(fullpathFilename)

    @staticmethod
    def ReplaceAutostartBatWithVbs():
        if platform.system() == "Windows":
            cmd = "schtasks /delete /tn zagent /f"
            os.system(cmd)
            cmd = "schtasks /create /tn zagent /tr C:\zagent\\autostart.vbs /sc minute /mo 1"
            os.system(cmd)


class PlatformInfo(object):
    def __init__(self):
        if platform.system() == "Windows":
            # use 32bit for all
            self.ID = "Windows"
            self.InstallPath = "C:\\zagent\\"
            self.AgentFilename = "zagentd.exe"
        if platform.system() == "Linux":
            self.ID = "Linux_" + platform.machine()
            self.InstallPath = "/usr/local/zagent/"
            self.AgentFilename = "zagentd"
        if platform.system() == "AIX":
            # like AIX_7_1
            self.ID = "AIX_" + platform.uname()[3] + "_" + platform.uname()[2]
            self.InstallPath = "/usr/local/zagent/"
            self.AgentFilename = "zagentd"


class Server(object):
    UpdatedFiles = []
    RemainedFiles = []
    RestartNeeded = False

    def __init__(self):
        if re.compile("^10|^11").match(Utils.GetIP()):
            self.ServerIP = "10.0.0.101"
            self.ServerActiveIP = "10.0.0.101"
            self.Repo = "http://10.0.0.101/agent/"
            self.UpdateFile = "http://10.0.0.101/agent/Linux/update.py"
            self.ConfigCenter = "http://10.0.0.101:22003/"
            return
        if re.compile("^12").match(Utils.GetIP()):
            self.ServerIP = "12.0.0.101"
            self.ServerActiveIP = "12.0.0.101"
            self.Repo = "http://12.0.0.101/agent/"
            self.UpdateFile = "http://12.0.0.101/agent/Linux/update.py"
            self.ConfigCenter = "http://12.0.0.101:22003/"
            return

    def updateFromRepo(self, id, installPath):
        ServerPath = self.Repo + id + "/"

        content = Utils.GetWebContent(ServerPath + "filelist.json")
        if content == "":
            print("get filelist error;")
            return

        for finfo in json.loads(content):
            filename = finfo["filename"]
            contentOld = ""
            if os.path.isfile(installPath + filename):
                contentOld = Utils.GetFileContent(installPath + filename)
            if hashlib.md5(contentOld).hexdigest() == finfo["md5"]:
                self.RemainedFiles.append(filename)
                continue
            contentNew = Utils.GetWebContent(ServerPath + filename)
            if contentNew == "":
                print("get " + filename + " error;")
                continue
            Utils.StopExecutable(filename)
            if Utils.WriteContentToFile(contentNew, installPath + filename):
                self.UpdatedFiles.append(filename)
            else:
                print(filename + " write error;")

    def updateCache(self, installPath):
        content = Utils.GetWebContent(self.ConfigCenter)
        if content == "":
            return
        indexList = json.loads(content)
        content = ""
        for t in indexList:
            content = Utils.GetWebContent(t["URL"])
            if content == "":
                continue
            if Utils.WriteContentToFile(content, installPath + t["Filename"]):
                self.UpdatedFiles.append(t["Filename"])

    def UpdateConfFile(self, installPath):
        if "zagentd.conf.template" in self.UpdatedFiles:
            content = (
                Utils.GetFileContent(installPath + "zagentd.conf.template")
                .replace("__ReplaceWithServerIP__", self.ServerIP)
                .replace("__ReplaceWithServerActiveIP__", self.ServerActiveIP)
                .replace("__ReplaceWithThisMachineIP__", Utils.GetIP())
            )
            if Utils.WriteContentToFile(content, installPath + "zagentd.conf"):
                self.UpdatedFiles.append("zagentd.conf")
                self.RestartNeeded = True
            else:
                print("zagentd.conf update error;")
        if "zagentd.userparams.conf" in self.UpdatedFiles:
            self.RestartNeeded = True


if __name__ == "__main__":
    PLATFORMINFO = PlatformInfo()
    SERVER = Server()
    SERVER.updateFromRepo(PLATFORMINFO.ID, PLATFORMINFO.InstallPath)
    SERVER.updateCache(PLATFORMINFO.InstallPath)
    SERVER.UpdateConfFile(PLATFORMINFO.InstallPath)
    Utils.RemoveRedundantFiles(PLATFORMINFO.InstallPath)
    Utils.ChmodExecutable(PLATFORMINFO.InstallPath)
    Utils.ReplaceAutostartBatWithVbs()
    if SERVER.RestartNeeded:
        Utils.StopExecutable(PLATFORMINFO.AgentFilename)
    if len(SERVER.RemainedFiles) > 0:
        print("Remained: " + ",".join(SERVER.RemainedFiles) + ";")
    if len(SERVER.UpdatedFiles) > 0:
        print("Updated: " + ",".join(SERVER.UpdatedFiles) + ";")
