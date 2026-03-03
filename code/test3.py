import urllib.request as k
print(k.urlopen('https://www.ibm.com').read().decode('utf-8'))