import requests
from collections import OrderedDict


def busca_dados_conversao(sigla):
    sigla=sigla.upper()
    request = requests.get(f'https://economia.awesomeapi.com.br/last/{sigla}')
    return request.json()

def converte_valor(moeda_original,moeda_final,valor_desejado):
    url_conversao=f'https://economia.awesomeapi.com.br/last/{moeda_original}-{moeda_final}'
    response=requests.get(url_conversao).json()
    nome_conversao=''
    valor_desejado_float=float(valor_desejado)

    for nome in response.keys():
        nome_conversao=nome
        
    valor_compra=float(response[nome_conversao]['bid'])
    valor_venda=float(response[nome_conversao]['ask'])

    calculo_conversao_compra=round((valor_desejado_float*valor_compra),2)
    calculo_conversao_venda=round((valor_desejado_float*valor_venda),2)
    valor_real=round(((calculo_conversao_venda+calculo_conversao_compra)/2),2)

    dict_conversao={
                    
                    "Nome": response[nome_conversao]['name'], 
                    f"mid-market rate {response[nome_conversao]['codein']}":str(valor_real),
                    f"Valor Compra {response[nome_conversao]['codein']}": str(calculo_conversao_compra),
                    f"Valor Venda {response[nome_conversao]['codein']}":str(calculo_conversao_venda),
                    
    }

    return OrderedDict(dict_conversao)
    
