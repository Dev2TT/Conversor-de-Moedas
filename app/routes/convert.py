from flask import Blueprint,jsonify,request
from helpers import *
convert_bp=Blueprint('/convert',__name__)


@convert_bp.route('/')
def messagem():
    return jsonify({'message':"Para utilizar, basta acessar a rota '/convert/' e informar as siglas da moeda original para a destino. Exemplo: USD-BRL"
                    }),200

@convert_bp.route("/convert/<string:moeda_original>-<string:moeda_final>",methods=['GET'])
def convert(moeda_original,moeda_final):
    try:
        conversao=converter(moeda_original,moeda_final)
        nome=''
        for nome_conversao in conversao.keys():
            nome +=nome_conversao       
        return jsonify({f'{conversao[nome]['name']}': f'{conversao[nome]['ask']}'}),200
    
    except Exception as e:
        return jsonify({'erro': f'{e}'}),400


@convert_bp.route('/moeda/<string:moeda>',methods=['GET'])
def get_dados_moeda(moeda):
    return jsonify(busca_dados_moeda(moeda))