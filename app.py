from flask import Flask

app = Flask (__name__)

@app.route('/')
def inicio():
    msjs = '''
    <h1> Inicio de mi proyecto </h1>
    <p> acerca de: http://127.0.0.1:5000/acerca </p>
    <p>tema1: http://127.0.0.1:5000/tema1 </p>
    <p>tema2: http://127.0.0.1:5000/tema2 </p>
    '''

    return msjs 

@app.route('/acerca')
def acerca():
    msjs = '''
    <h1> Acerca de: </h1>
    <p>Nombre: Melannie Abril Pascual Torres </p>
    <p>Grado y grupo: 3D </p>
    <p>24308060610062@cetis61.edu.mx </p>
    '''
    
    return msjs 

@app.route('/tema1')
def tema1():
    msjs = '''
    <h1>lapis</h1>
    <p>dfhguord</p>
    <p>.</p>
    <p>sisii</p>
    '''
    
    return msjs

@app.route('/tema2')
def tema2():
    msjs = '''
    <h1>Queso</h1>
    <p>hola no se que poner aqui</p>
    <p>pruebass</p>
    <p>ayud</p>
    '''
    
    return msjs

if __name__ == '__main__':
    app.run(debug=True)