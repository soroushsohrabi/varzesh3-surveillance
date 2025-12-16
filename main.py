import time
import threading
import requests
from bs4 import BeautifulSoup
from lxml import etree

links=[]
downloaded=[]
broken=[]
def get_links():
    web=requests.get("https://www.varzesh3.com/")
    soup = BeautifulSoup(web.content, "html.parser")
    dom = etree.HTML(str(soup))
    results = dom.xpath('//*[@id="v3-app"]/div[1]/div/div/div[1]/div[2]/div[3]/div/div[2]/div/div[3]/div')
    for r in results:
        tags = r.xpath('.//a/@href')
        for href in tags:
            if href not in links:
                links.append(href)
    with open("links.txt","w") as f:
        for link in links:
            f.write(link+"\n")
review=[]
def get_img(link:str):
    try:
        link=link.strip()
        web=requests.get(link)
        soup = BeautifulSoup(web.content, "html.parser")
        dom = etree.HTML(str(soup))
        result = dom.xpath('/html/body/div/div[1]/div/div/div[2]/div[2]/div[2]/div/img')
        img = result[0].get('src').strip()
        name=img.split('/')[-1].split('.')[0]
        web = requests.get(img)
        with open("images/" + f"{name}.jpg", "wb") as f:
            f.write(web.content)
        downloaded.append(link)
        print(f"Downloaded: {link}")
    except:
        if link not in review:
            review.append(link)
        elif link in review:
            broken.append(link)
        else:
            pass


m=0
i=0
while True:
    try:
        act = [th.name for th in threading.enumerate()]
        start=time.time()
        if m >= 5:
            th1 = threading.Thread(target=get_links, name="th1")
            th1.start()
            print("new")
            m = 0
        if act.count("th2")<5 and len(links)>0:
            if links[i] not in downloaded and links[i] not in broken:
                th2 = threading.Thread(target=get_img, args=(links[i],), name="th2")
                th2.start()
            i += 1
        time.sleep(1)
        finish = time.time()
        m += (finish - start)
    except ConnectionResetError:
        time.sleep(60)
        pass


