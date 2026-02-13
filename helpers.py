import requests

def busca_dados_moeda(sigla):
    sigla=sigla.upper()
    request = requests.get(f'https://economia.awesomeapi.com.br/last/{sigla}')
    return request.json()

def converter(moeda_original,moeda_final):
    url_conversao=f'https://economia.awesomeapi.com.br/last/{moeda_original}-{moeda_final}'
    response=requests.get(url_conversao)

    return response.json()
