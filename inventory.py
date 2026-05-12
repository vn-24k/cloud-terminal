import os, json, datetime

def scan_projects():
    # Mapeia os arquivos na sua pasta de trabalho
    files = os.listdir('.')
    inventory = {
        "last_sync": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "files_count": len(files),
        "file_list": files,
        "system_node": "Termux_Android_13"
    }
    
    with open("map.json", "w") as f:
        json.dump(inventory, f, indent=4)
    print(">>> Mapa do sistema gerado.")

if __name__ == "__main__":
    scan_projects()
