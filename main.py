from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from deep_translator import GoogleTranslator

app = FastAPI()

class CeviriIstegi(BaseModel):
    metin: str
    hedef_dil: str = "en"
    kaynak_dil: str = "tr" 

# Kullanıcı siteye girdiğinde index.html'i okuyup ekrana basıyoruz
@app.get("/", response_class=HTMLResponse)
def ana_sayfa():
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return "<h1>index.html dosyası bulunamadı!</h1>"

@app.post("/cevir")
def cevir(istek: CeviriIstegi):
    if not istek.metin or not istek.metin.strip():
        raise HTTPException(status_code=400, detail="Lütfen bir metin girin.")
        
    try:
        ileri_cevirmen = GoogleTranslator(source=istek.kaynak_dil, target=istek.hedef_dil)
        cevrilmis_metin = ileri_cevirmen.translate(istek.metin)
        
        ters_cevirmen = GoogleTranslator(source=istek.hedef_dil, target=istek.kaynak_dil)
        saglama_metni = ters_cevirmen.translate(cevrilmis_metin)
        
        return {
            "cevrilmis_metin": cevrilmis_metin,
            "saglama_metni": saglama_metni
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Çeviri yapılamadı.")