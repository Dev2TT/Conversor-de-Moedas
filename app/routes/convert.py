from flask import Blueprint,jsonify
from app.services.awesome_api import converte_valor,busca_dados_conversao


convert_bp=Blueprint('/convert',__name__)


@convert_bp.route('/')
def messagem():
    return jsonify({'message':"Para utilizar, basta acessar a rota '/convert/' e informar as siglas da moeda original para a destino e o valor. Exemplo: /convert/USD-BRL/300.00; Será retornado o nome da conversão solicitada, valor de compra e valor de venda"
                    }),200

@convert_bp.route("/convert/<string:moeda_original>/<string:moeda_final>/<string:valor_desejado>",methods=['GET'])
def convert(moeda_original,moeda_final,valor_desejado):
    try:
        conversao=converte_valor(moeda_original,moeda_final,valor_desejado)
        return jsonify(conversao),200
    
    except Exception as e:
        return jsonify({'erro': f'{e}'}),400


@convert_bp.route('/moeda/<string:moeda>',methods=['GET'])
def get_dados_moeda(moeda):
    return jsonify(busca_dados_conversao(moeda))