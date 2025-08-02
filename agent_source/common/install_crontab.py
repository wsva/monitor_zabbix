# coding=utf-8
import os
import platform

# For Windows: set scheduled tasks
CommandWindows = """
chcp 437
schtasks /delete /tn zagent /f
schtasks /create /tn zagent /tr C:\zagent\\autostart.vbs /sc minute /mo 1
C:\zagent\zagentd.exe -c C:\zagent\zagentd.conf --install
"""

# For Linux: add cron jobs
CommandLinux = """
echo "* * * * * /usr/local/zagent/autostart.sh" >> /var/spool/cron/root
"""

# For AIX: add cron jobs and restart cron process
# 1, kill cron process; 2, it will restart automatically; 3, ensure the change takes effect
CommandAIX = """
echo "* * * * * /usr/local/zagent/autostart.sh" >> /var/spool/cron/crontabs/root
kill -9 `ps -ef|grep -v grep|grep "[^a-zA-Z]cron$"|awk '{printf $2}'`
"""

if platform.system() == "Windows":
    os.system(CommandWindows)
if platform.system() == "Linux":
    os.system(CommandLinux)
if platform.system() == "AIX":
    os.system(CommandAIX)