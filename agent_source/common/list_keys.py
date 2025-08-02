# coding=utf-8
import json

if __name__ == "__main__":
    obj_list = []
    with open("LLjkd.userparams.conf", "r") as f:
        for line in f:
            if not line.startswith("UserParameter=gm_"):
                continue
            key = line.split("=")[1].split(",")[0].strip()
            obj_list.append({"key": key})
    jsonString=json.dumps(obj=obj_list, default=lambda o: o.__dict__, ensure_ascii=False)
    print(jsonString.encode("utf-8"))
