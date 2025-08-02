# deployment
The monitoring system uses zabbix to gather metrics.
+ 1, install zabbix server and database
+ 2, download zabbix agent and rename to zagentd to avoid conflicts
+ 3, agent listen to port 10150

# install agent
`````
cd /usr/local
mkdir zagent
cd /usr/local/zagent

wget http://server-ip/common/install_update.py
python install_update.py
python update.py
python install_crontab.py
`````

# make version
+ manually maintain agent_source
+ execute make_version.sh to generate agent directory
+ upload agent directory to nginx server