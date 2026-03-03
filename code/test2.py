import urllib.parse

url="http://www.ibm.com.1234/domains/engineering/computer-science.html"

#create a tuple with the parts of the url

tp=urllib.parse.urlparse(url)
print(tp)
print(tp.scheme)
print(tp.netloc)
print(tp.path)
print(tp.params)
print(tp.port)
print(tp.query)
print(tp.fragment)