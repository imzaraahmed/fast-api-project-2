from fastapi import FASTAPI,UploadFile, File
app = FASTAPI()
@app.get('/')
def root():
    return 'Hello World'