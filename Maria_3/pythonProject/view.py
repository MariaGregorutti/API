from flask import  flask, jsonify, request
from main import app, con

@app.route('/listar_livro', methods=['GET'])
def listar_livros():
    try:
        cur = con.cursor('select id_livros, titulo, autor, ano_publicacao FROM livros')
        livro = cur.fetchall()

        livro_lista = []
        for livros in livro:
            livro_lista.append({
                'id_livro': livros[0]
                ,'titulo': livros[1]
                , 'autor': livros[2]
                ,'ano_publicacao': livros[3]
            })

        return jsonify(mensagem='Lista de Livros', livro=livro_lista)
    except Exception as e:
        return jsonify({'message': "Erro ao consultar banco de dados: {e}"}), 500
    finally:
        cur.close()
