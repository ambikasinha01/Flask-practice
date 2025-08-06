from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from urllib.parse import quote_plus
from flask import Flask,request,jsonify

app=Flask(__name__)  #flask app created 

# Encode special characters
username = quote_plus("ambikasinhaddn")
password = quote_plus("Ambika@2003")  # '@' becomes '%40'

# Construct the URI safely
uri = f"mongodb+srv://{username}:{password}@cluster0.jfdbm6y.mongodb.net/?retryWrites=true&w=majority"

# Connect to MongoDB
client = MongoClient(uri, server_api=ServerApi('1'), tlsAllowInvalidCertificates=True)
db=client["mydb"]
collection=db["names"]

try:
    client.admin.command('ping')
    print(" Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(" Error:", e)
    
 
@app.route('/names',methods=["POST"])
def handle_name():
    if request.is_json:
        data=request.get_json()
        name=data.get("name")
        if not name:
            return jsonify({"Error":"Missing Fields"}),400
        collection.insert_one({"name":name})
        return jsonify({"Message":"Data recieved","name":name}),200
    else:
        return  jsonify({"Error":"Request must be json"}),415
    
@app.route('/getnames',methods=["GET"])
def get_names():
    allnames=[doc["name"] for doc in collection.find()]
    return jsonify(names=allnames),200

if __name__=="__main__":
    app.run(debug=True)
