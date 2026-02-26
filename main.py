from fastapi import FastAPI,HTTPException, Path
import json 
app= FastAPI()
@app.get("/")
def first():
    return{"message": "Hello World"}
@app.get("/about")
def about():
    return{"message":"This is a FastAPI application."}
# Extract the data from the Json file 
def load_data():
    with open("data.json",'r') as f:
        data = json.load(f)
    return data
@app.get("/view")    
def view():
    data = load_data()
    return data
# Extract the data from its id 
@app.get('/student/{student_id}')
def get_student(student_id: str=Path(...,description="This is the if of the student you have to weite here",example='P001')):
    data = load_data()
    
    if student_id in data:
            return data[student_id]
    raise HTTPException(status_code=404, detail="Student not found")
