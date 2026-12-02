from bs4 import BeautifulSoup
import requests

urlRS = "https://g1.globo.com/rs/rio-grande-do-sul/"
urlAM = "https://g1.globo.com/am/amazonas/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}

responseRS = requests.get(urlRS, headers=headers)
responseAM = requests.get(urlAM, headers=headers)

#print(response.status_code)  # Print the status code to check if the request was successful

if responseRS.status_code == 200:
    responseRS.encoding = "utf-8"

    soup = BeautifulSoup(responseRS.text, "html.parser")

    noticias = soup.find_all("div", class_="feed-post-body")

    i = 1

    print("")
    print("----- Principais Manchetes do Rio Grande do Sul -----")
    print("")
    
    for noticia in noticias:    
        manchete = noticia.find("a", class_="feed-post-link")
        
        print(f"Manchete {i}: {manchete.text.strip()}")
        print("")
        
        i += 1
else:
    print("Failed to retrieve the webpage. Status code:", responseRS.status_code)

if responseAM.status_code == 200:
    responseAM.encoding = "utf-8"

    soup = BeautifulSoup(responseAM.text, "html.parser")

    noticias = soup.find_all("div", class_="feed-post-body")

    i = 1

    print("")
    print("----- Principais Manchetes do Amazonas -----")
    print("")
    
    for noticia in noticias:
        manchete = noticia.find("a", class_="feed-post-link")
        
        print(f"Manchete {i}: {manchete.text.strip()}")
        print("")
        
        i += 1
else:
    print("Failed to retrieve the webpage. Status code:", responseAM.status_code)

