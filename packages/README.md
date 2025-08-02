# About
put python install packages here:
`````
for Windows:
python
pip
wheel
psutil
`````

# Install Python Environment
下载以下安装包到C:\python目录
python-2.7.2.msi
setuptools-40.6.2.zip
pip-18.1.zip
wheel-0.32.3-py2.py3-none-any.whl
psutil-5.4.8-cp27-none-win32.whl

1，安装python-2.7.2.msi，假设安装目录为C:\Python27\

2，解压setuptools-40.6.2.zip，在命令行进入目录，安装
cd C:\python\setuptools-40.6.2
python setup.py install

3，解压pip-18.1.zip，在命令行进入目录，安装
cd C:\Users\Administrator\Desktop\python包\pip-18.1\pip-18.1
python setup.py install

4，进入scripts目录下，使用pip命令安装wheel和psutil
cd C:\Python27\Scripts
pip install C:\python\wheel-0.32.3-py2.py3-none-any.whl
pip install C:\python\psutil-5.4.8-cp27-none-win32.whl

5，将Scripts目录加到环境变量中，这样就不用CD到scripts目录执行pip等命令
path=%path%;C:Python27\Scripts
