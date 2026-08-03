from fastapi import FastAPI
import uvicorn
import psycopg2

app=FastAPI()
@app.get("/")
def home():
    return {"Hello": "World"}



@app.get("/db-check")
def db_check():
    conn=psycopg2.connect(
        host="db",
        database="mydb",
        user="myuser",
        password="mypassword"   
    )
    
    
    curr=conn.cursor()
    curr.execute("SELECT VERSION();")  
    result=curr.fetchone()
    curr.close()
    conn.close()
    return {"PostgreSQL Version": result}
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    