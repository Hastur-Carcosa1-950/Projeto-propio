from flask import Flask
import random

app = Flask(__name__)

facts_list = ["yOu aRe An iDiot",
              "YoU arE An Idiot",
              "YOu Are AN idIOt",
              "01111001 01101111 01110101 00100000 01100001 01110010 01100101 00100000 01100001 01101110 00100000 01101001 01100100 01101001 01101111 01110100 00100001"]


@app.route("/")
def index():
    return """
    <h1>Pagina inicial<h1>
    <a href="/you are an idiot">Veja algo idiota!</a> 
    """
@app.route("/you are an idiot")
def fact_list():
    
    return f'<p>{random.choice(facts_list)}</p>'


@app.route("/segredo") 
def secret():
    return """
    <h3>Era pra aparecer a imagem que aparece nos arquivos de doki doki depois que a sayori e deletada do jogo mas nao consegui fazer ela aparecer<h3>
    """
app.run(debug=True)

@app.route("/home")
def casa():

    return "<h2>Pagina inicial</h2>"
