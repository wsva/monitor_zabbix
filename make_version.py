#!/usr/bin/env python
# coding=utf-8

import os
import re
import sys
import json
import shutil
import hashlib


def prepare_directory_agent():
    if not os.path.isdir("agent_source"):
        print("directory agent_source does not exist")
        sys.exit(1)

    if os.path.isdir("agent"):
        shutil.rmtree("agent")

    if os.path.isdir("agent"):
        print("remove directory agent failed")
        sys.exit(1)

    print("copy agent_source to agent")
    shutil.copytree("agent_source", "agent", False)

    print("copy common files to Linux and Windows")
    os.system("\cp -f agent/common/* agent/Linux/")
    os.system("\cp -f agent/common/* agent/Windows/")
    shutil.rmtree("agent/common")

    # remove invalid directories and files
    for d in os.listdir("agent"):
        dpath = os.path.join("agent", d)
        # there should only be directories
        if os.path.isfile(dpath):
            os.remove(dpath)
            continue
        # there should only be files
        for f in os.listdir(dpath):
            fpath = os.path.join(dpath, f)
            if not os.path.isfile(fpath):
                shutil.rmtree(fpath)
                continue
            if re.search("~", f):
                os.remove(fpath)
                continue


def generate_filelist(base_dir):
    obj_list = []
    for f in os.listdir(base_dir):
        f_tmp = open(os.path.join(base_dir, f), "rb")
        f_content = f_tmp.read()
        f_tmp.close()
        obj_list.append({"filename": f, "md5": hashlib.md5(f_content).hexdigest()})

    json_str = json.dumps(obj=obj_list, ensure_ascii=False)

    with open(os.path.join(base_dir, "filelist.json"), "w") as filelist:
        filelist.write(json_str)


if __name__ == "__main__":
    print("prepare directory agent")
    prepare_directory_agent()
    
    print("generate filelist")
    for d in os.listdir("agent"):
        dpath = os.path.join("agent", d)
        generate_filelist(dpath)
    
    print("SUCCESS!")
