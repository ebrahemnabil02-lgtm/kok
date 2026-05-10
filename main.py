from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from gradio_client import Client, handle_file
import os

app = FastAPI()

# حل مشكلة الـ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Kolors Virtual Try-On API is Live!"}

@app.post("/tryon")
async def try_on(person: UploadFile = File(...), garment: UploadFile = File(...)):
    try:
        # حفظ الصور مؤقتاً
        with open("person.jpg", "wb") as f: f.write(await person.read())
        with open("garment.jpg", "wb") as f: f.write(await garment.read())
        
        # الاتصال بموديل Kolors على Hugging Face
        client = Client("Kwai-Kolors/Kolors-Virtual-Try-On")
        result = client.predict(
            person_img=handle_file("person.jpg"),
            garment_img=handle_file("garment.jpg"),
            seed=0,
            is_checked=True,
            api_name="/predict"
        )
        
        # النتيجة في موديل Kolors غالباً بتكون رابط صورة
        return {"status": "success", "result_url": result}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}