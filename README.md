# How to prevent Path Traversal

CVE-2021-41773 Apache path traversal : https://hub.docker.com/r/blueteamsteve/cve-2021-41773


## Run server :
```
sudo mkdir d_share
sudo cp secure.txt ~/d_share
sudo docker run --name my_container -v ~/d_share:/d_share -dit -p 8080:80 blueteamsteve/cve-2021-41773:no-cgid
```

## Attack :
```
python3 path_traversal.py
```

## Defense :
```
sudo docker ps -a
sudo docker exec -it ID bash
cat /d_share/secure.txt >> /usr/local/apache2/conf/httpd.conf
apachectl restart
```

## Reset :
```
sudo docker stop ID
sudo docker rm ID
sudo docker run -dit -p 8080:80 blueteamsteve/cve-2021-41773:no-cgid
```