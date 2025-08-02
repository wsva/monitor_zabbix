#!/bin/sh
echo "upload packages"
rm -rf /var/www/html/packages
cp -r ./packages /var/www/html/

echo "make and upload new version"
python ./make_version.py
rm -rf /var/www/html/agent
cp -r ./agent /var/www/html/agent

echo "finished"
