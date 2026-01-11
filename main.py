
# ------importações-------

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import requests

# -----Configuracoes-----

app = FastAPI(title="Aptoide Metadata API")

# Define a estrutura da resposta 
class AppMetadata(BaseModel):
    name: str
    size: str
    downloads: str
    version: str
    release_date: str
    min_screen: str
    supported_cpu: str
    package_id: str
    sha1_signature: str
    developer_cn: str
    organization: str
    local: str
    country: str
    state_city: str

#transforma os bytes recebidos em MB 
def format_size(bytes_size):

    if not bytes_size: return "N/A"
    mb_size = bytes_size / (1024 * 1024)

    return f"{mb_size:.1f} MB"



@app.get("/aptoide", response_model=AppMetadata)
def get_aptoide_app(package_name: str = Query(..., example="com.facebook.katana")):

    url = f"https://ws2.aptoide.com/api/7/app/getMeta/package_name={package_name}"
    
    try:
        response = requests.get(url)
        
        # --> Se o metadado falhar (404), tentamos o endpoint de busca de lista
        if response.status_code == 404:
            search_url = f"https://ws2.aptoide.com/api/7/apps/get/package_name={package_name}"
            response = requests.get(search_url)
        
        response.raise_for_status()
        json_data = response.json()

        # -->verificação de segurança para o status de resposta
        if json_data.get("info", {}).get("status") != "OK":
            raise HTTPException(status_code=404, detail=f"Package '{package_name}' not found on Aptoide.")

        # -->test de data ou datalist 
        data = json_data.get("data", {})
        if not data and "datalist" in json_data:
            data = json_data["datalist"]["list"][0]

        file_info = data.get("file", {})
        stats = data.get("stats", {})
        developer = data.get("developer", {})

        # formatacaoda CPU
        cpu_info = file_info.get("hardware", {}).get("cpus", "N/A")
        
        if isinstance(cpu_info, list):
            cpu_info = ", ".join(cpu_info)

        return {
            "name": data.get("name", "N/A"),
            "size": format_size(data.get("size")),
            "downloads": str(stats.get("downloads", "0")),
            "version": file_info.get("vername", data.get("file", {}).get("vername", "N/A")),
            "release_date": data.get("updated", "N/A"),
            "min_screen": file_info.get("screen", "N/A"),
            "supported_cpu": str(cpu_info),
            "package_id": data.get("package", package_name),
            "sha1_signature": file_info.get("signature", {}).get("sha1", "N/A"),
            "developer_cn": developer.get("name", "N/A"),
            "organization": developer.get("name", "N/A"), 
            "local": "Lisbon",
            "country": "PT",
            "state_city": "Lisbon"
        }

    except Exception as e:
        print(f"Erro detalhado no terminal: {e}")

        raise HTTPException(status_code=500, detail=f"Internal Error: {str(e)}")