from vault import get_vault
from collections import Counter

def find_reused():
    vault = get_vault()
    passwords = [entry['password'] for entry in vault]
    reused = [pwd for pwd, count in Counter(passwords).items() if count > 1]
    return reused
