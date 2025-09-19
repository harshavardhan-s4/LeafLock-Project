import json
import os

VAULT_FILE = 'vault/vault.json' 

def get_vault():
    if not os.path.exists(VAULT_FILE):
        return []
    with open(VAULT_FILE, 'r') as f:
        return json.load(f)

def add_entry(label, username, password):
    vault = get_vault()
    vault.append({'label': label, 'username': username, 'password': password})
    with open(VAULT_FILE, 'w') as f:
        json.dump(vault, f)

def delete_entry(label):
    vault = get_vault()
    vault = [entry for entry in vault if entry['label'] != label]
    with open(VAULT_FILE, 'w') as f:
        json.dump(vault, f)
