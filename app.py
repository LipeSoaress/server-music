from flask import Flask, jsonify, render_template
from flask_cors import CORS
from collections import defaultdict

app = Flask(__name__)
CORS(app)

musicas = [
    {
        "id": 1,
        "title": "Bahia",
        "artist": "Alee",
        "url": "/static/musicas/Alee - Bahia - Hash Produções (youtube).mp3",
        "imageUrl": "/static/assets/alee_album.png"
    },
    {
        "id": 2,
        "title": "Shameless",
        "artist": "Camila Cabello",
        "url": "/static/musicas/Camila Cabello - Shameless (Official Video).mp3",
        "imageUrl": "/static/assets/camila.cabello.png"
    },
    {
        "id": 3,
        "title": "Dinheiro de Trap",
        "artist": "Phl Notunrboy",
        "genero": "Pop",
        "url": "/static/musicas/Dinheiro de Trap - Phl Notunrboy (youtube).mp3",
        "imageUrl": "/static/assets/phl.png"
    },
    {
        "id": 4,
        "title": "DONA",
        "artist": "Luan Santana",
        "genero": "Pop",
        "url": "/static/musicas/Luan Santana - DONA feat. Léo Foguete (Luan City Festival THE END).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 5,
        "title": "Garotas não merecem chorar",
        "artist": "Luan Santana",
        "url": "/static/musicas/Luan Santana - Garotas não merecem chorar (Novo DVD - O nosso tempo é hoje).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 6,
        "title": "Tanto Faz",
        "artist": "Luan Santana",
        "url": "/static/musicas/Luan Santana - Tanto Faz - (DVD O Nosso Tempo é hoje).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 7,
        "title": "Stay With Me",
        "artist": "Miki Matsubara",
        "url": "/static/musicas/Miki Matsubara - Stay With Me HD.mp3",
        "imageUrl": "/static/assets/staywithme.png"
    },
    {
        "id": 8,
        "title": "Espresso",
        "artist": "Sabrina Carpenter",
        "url": "/static/musicas/Sabrina - Espresso.mp3",
        "imageUrl": "/static/assets/sabrina_album.png"
    },
    # Novas músicas adicionadas
    {
        "id": 9,
        "title": "The Boy Is Mine",
        "artist": "Brandy",
        "url": "/static/musicas/The Boy Is Mine - Brandy (youtube).mp3",
        "imageUrl": "/static/assets/brandy_album.png"
    },
    {
        "id": 10,
        "title": "Tudo que você quiser",
        "artist": "Luan Santana",
        "url": "/static/musicas/Luan Santana - Tudo que você quiser - (DVD O nosso tempo é hoje) - Luan Santana (youtube).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 11,
        "title": "Coração Cigano",
        "artist": "Luan Santana feat Luísa Sonza",
        "url": "/static/musicas/Luan Santana - CORAÇÃO CIGANO feat Luísa Sonza (LUAN CITY) - Luan Santana (youtube).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 12,
        "title": "Abalo Emocional",
        "artist": "Luan Santana",
        "url": "/static/musicas/Luan Santana - ABALO EMOCIONAL (Baixinha Invocada) (LUAN CITY) - Luan Santana (youtube).mp3",
        "imageUrl": "/static/assets/luansantana_album.png"
    },
    {
        "id": 13,
        "title": "Get It Together",
        "artist": "702",
        "url": "/static/musicas/Get It Together - 702 (youtube).mp3",
        "imageUrl": "/static/assets/702_album.png"
    },
    {
        "id": 14,
        "title": "Tua Ex É Uma Delícia🥵",
        "artist": "Anderson Neiff",
        "url": "/static/musicas/Anderson Neiff - Tua Ex É Uma Delícia🥵 - NUMBER ONE (youtube).mp3",
        "imageUrl": "/static/assets/anderson.png"
    },
    {
        "id": 15,
        "title": "Love Me",
        "artist": "Realestk",
        "url": "/static/musicas/Love Me - Realestk (youtube).mp3",
        "imageUrl": "/static/assets/love-me.png"
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/historico')
def historico():
    return render_template('historico.html')

@app.route('/config')
def config():
    return render_template('config.html')

@app.route('/search')
def search():
    return render_template('search.html')

@app.route('/playermusic')
def playermusic():
    return render_template('playermusic.html')

@app.route('/secondplayer')
def secondplayer():
    return render_template('secondplayer.html')

@app.route('/newplayer')
def newplayer():
    return render_template('newplayer.html')

@app.route('/api/saude')
def saude():
    return jsonify({"status": "ok", "count": len(musicas)})

@app.route('/api/musicas')
def listar_musicas():
    return jsonify(musicas)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)
