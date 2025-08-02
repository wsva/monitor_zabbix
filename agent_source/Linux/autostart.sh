#!/bin/sh

ps -ef | grep -v grep | grep "zagentd -c /usr/local/zagent/zagentd.conf"
if [ $? -ne 0 ]
then
    /usr/local/zagent/zagentd -c /usr/local/zagent/zagentd.conf
fi
