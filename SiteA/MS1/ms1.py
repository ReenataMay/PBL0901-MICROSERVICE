from flask import Flask, jsonify, request
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('../DB-A.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()
    description = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "MS1 Server Ready"

class CAR(Resource):
    def get(self):
        search_query = request.args.get('search', None)

        if search_query:
            rows = TBCarsWeb.select().where(
                (TBCarsWeb.carname.contains(search_query)) |
                (TBCarsWeb.carbrand.contains(search_query)) |
                (TBCarsWeb.carmodel.contains(search_query))
            )
        else:
            rows = TBCarsWeb.select()

        datas=[]

        for row in rows:
            datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice,
            'description':row.description
        })
        return jsonify(datas)

    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserData.add_argument('description')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')
        fDescription = parserAmbilData.get('description')

        car_simpan = TBCarsWeb.create(
            carname = fName,
            carbrand = fBrand, 
            carmodel = fModel,
            carprice = fPrice,
            description = fDescription
            )

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice,
                'description':row.description
            })
        return jsonify(datas)

    def put(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('id', type=int, required=True, help='Car ID is required')
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserData.add_argument('description')

        parserAmbilData = parserData.parse_args()

        try:
            car = TBCarsWeb.get_by_id(parserAmbilData['id'])
            if parserAmbilData.get('carname'):
                car.carname = parserAmbilData['carname']
            if parserAmbilData.get('carbrand'):
                car.carbrand = parserAmbilData['carbrand']
            if parserAmbilData.get('carmodel'):
                car.carmodel = parserAmbilData['carmodel']
            if parserAmbilData.get('carprice'):
                car.carprice = parserAmbilData['carprice']
            if parserAmbilData.get('description'):
                car.description = parserAmbilData['description']
            car.save()
            return jsonify({'message': 'Car updated successfully'})
        except TBCarsWeb.DoesNotExist:
            return {'message': 'Car not found'}, 404

    def delete(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('id', type=int, required=True, help='Car ID is required')

        parserAmbilData = parserData.parse_args()

        try:
            car = TBCarsWeb.get_by_id(parserAmbilData['id'])
            car.delete_instance()
            return jsonify({'message': 'Car deleted successfully'})
        except TBCarsWeb.DoesNotExist:
            return {'message': 'Car not found'}, 404

api.add_resource(CAR, '/cars/', endpoint="cars/")


if __name__ == '__main__':
    create_tables()
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5051
        )