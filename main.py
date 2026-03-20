from fastapi import FastAPI, Body
 
app= FastAPI()
 
productos=[
    {
        "codigo": 1,
        "nombre": "esfero",
        "valor" : 3500,
        "existencias" : 10
    },
    {
        "codigo": 2,
        "nombre": "cuaderno",
        "valor" : 5000,
        "existencias" : 15
    },
    {
        "codigo": 3,
        "nombre": "lapiz",
        "valor" : 200,
        "existencias" : 12
    }
]
@app.get('/')
def mensaje():
    return 'Bienvenido a  FAstAPI ingenieros de Sistemas y Computacion'
 
#@app.get('/{nombre}/{codigo}')
#def mensaje2(nombre:str,codigo:int):
    #return f'Bienvenido {nombre}, su codigo es {codigo}'
 
@app.get('/uno/')
def mensaje3(edad:int,nombre:str):
    return f'{nombre} su edad es {edad}'
 
@app.get('/productos')
def listProductos():
    return productos


@app.get('/productos/{cod}')
def findProducto(cod:int):
    for prod in productos:
        if prod["codigo"] ==cod:
            return prod
        
@app.get('/productos/')
def findProducto2(nom:str):
    for prod in productos:
        if prod["nombre"] ==nom:
            return prod
@app.post("/productos")
def createProducto(cod:int,nom:str,val:float,ext:int):
    productos.append({
        "codigo" : cod ,
        "nombre" : nom ,
        "valor" : val ,
        "existencias" : ext ,
    })
    return productos


@app.post("/productos2")
def createProducto2(
    cod:int=Body(),
    nom:str=Body(),
    val:float=Body(),
    ext:int=Body()):
    productos.append({
        "codigo" : cod ,
        "nombre" : nom ,
        "valor" : val ,
        "existencias" : ext ,
    })
    return productos

@app.put("/productos{cod}")
def updateProducto(cod:int,
    nom:str=Body(),
    val:float=Body(),
    ext:int=Body()):
    for prod in productos:
        if prod["codigo"]==cod:
            prod["nombre"]=nom
            prod["valor"]=val
            prod["existencias"]=ext
    return productos

@app.delete("/productos{cod}")
def deleteProducto(cod:int):
    for prod in productos:
        if prod["codigo"]==cod:
            productos.remove(prod)
    return productos