from flask import Flask,request,jsonify
app=Flask(__name__)  #flask app created 

@app.route('/hello',methods=["GET"]) #must be above the function
def hello():
    return "This is get request"

@app.route('/api/data',methods=["POST"]) #we will provide data to the internet 
def handle_data():
    if request.is_json:  #to check the data given is in json format
        data=request.get_json() #retrieve data
        name=data.get("name")
        age=data.get("age")
        if not name or not age:
            return jsonify({"error":"missing fields"}),400  #client side error
        #500 : server side error 
        return jsonify({"Message":"Data received","name":name,"age":age}),200 # success code
    else:
        return jsonify({"Error":"Request must be json"}),415
   
name_list=[] 
@app.route('/names',methods=["POST"])
def handle_name():
    if request.is_json:
        data=request.get_json()
        name=data.get("name")
        if not name:
            return jsonify({"Error":"Missing Fields"}),400
        name_list.append(name)
        return jsonify({"Message":"Data recieved","name":name}),200
    else:
        jsonify({"Error":"Request must be json"}),415
        
@app.route('/get_name',methods=["GET"])
def getname():
    return jsonify(name=name_list)

if __name__=="__main__":
    app.run(debug=True)