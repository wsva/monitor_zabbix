#!/usr/bin/env python
# coding=utf-8

import MySQLdb
import sys
import os
import commands

CONNECTION = MySQLdb.connect('10.0.0.1', 'zabbix', 'zabbix', 'zabbix_server', charset='utf8')
CURSOR = CONNECTION.cursor()

if __name__ == "__main__":
    CURSOR.execute('SELECT host FROM `hosts` where available > 0;')
    result = CURSOR.fetchall()
    for ip in list(result):
        print(str(ip[0]))
        cmd = 'zabbix_get -s ' + str(ip[0]) + ' -p 10050 -k "UPDATE"'
        output = commands.getoutput(cmd)
        print(output)
        print()
