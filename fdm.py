import requests
import json

FTD_HOST = "https://10.10.20.65"
USERNAME = "admin"
PASSWORD = "senha"

def get_token():
    auth_url = f"{FTD_HOST}/api/fdm/latest/fdm/token"
    auth_payload = {
        "grant_type": "password",
        "username": USERNAME,
        "password": PASSWORD
    }
    headers = {"Content-Type": "application/json"}
    resp = requests.post(auth_url, headers=headers, data=json.dumps(auth_payload), verify=False)
    if resp.status_code == 200:
        return resp.json()["access_token"]
    else:
        print("Erro na autenticação:", resp.text)
        exit()

def create_object(token):
    name = input("Nome do objeto: ")
    value = input("Rede/Host (ex: 192.168.1.0/24): ")
    payload = {
        "type": "networkobject",
        "name": name,
        "description": f"Objeto {name} criado via Python",
        "subType": "NETWORK",
        "value": value
    }
    url = f"{FTD_HOST}/api/fdm/latest/object/networks"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    resp = requests.post(url, headers=headers, data=json.dumps(payload), verify=False)
    print(resp.status_code, resp.text)

def list_objects(token):
    url = f"{FTD_HOST}/api/fdm/latest/object/networks"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    resp = requests.get(url, headers=headers, verify=False)
    if resp.status_code == 200:
        data = resp.json()
        for obj in data.get("items", []):
            print(f"- {obj['name']} ({obj['value']}) ID: {obj['id']}")
    else:
        print("Erro ao listar objetos:", resp.text)

def update_object(token):
    obj_id = input("ID do objeto a atualizar: ")
    new_value = input("Novo valor da rede (ex: 10.10.200.0/24): ")
    url = f"{FTD_HOST}/api/fdm/latest/object/networks/{obj_id}"
    payload = {
        "type": "networkobject",
        "name": "AtualizadoPython",
        "description": "Objeto atualizado via Python",
        "subType": "NETWORK",
        "value": new_value
    }
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    resp = requests.put(url, headers=headers, data=json.dumps(payload), verify=False)
    print(resp.status_code, resp.text)

def delete_object(token):
    obj_id = input("ID do objeto a deletar: ")
    url = f"{FTD_HOST}/api/fdm/latest/object/networks/{obj_id}"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    resp = requests.delete(url, headers=headers, verify=False)
    print(resp.status_code, resp.text)

if __name__ == "__main__":
    token = get_token()
    while True:
        print("\nEscolha uma opção:")
        print("1 - Criar objeto")
        print("2 - Listar objetos")
        print("3 - Atualizar objeto")
        print("4 - Deletar objeto")
        print("5 - Sair")
        choice = input("Opção: ")

        if choice == "1":
            create_object(token)
        elif choice == "2":
            list_objects(token)
        elif choice == "3":
            update_object(token)
        elif choice == "4":
            delete_object(token)
        elif choice == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")
