#!/usr/bin/env python
import urllib.request
import sys
import time
import json

# Aguarda 2 segundos para o servidor iniciar
time.sleep(2)

try:
    with urllib.request.urlopen("http://localhost:8000/health", timeout=5) as response:
        if response.status == 200:
            data = json.loads(response.read().decode('utf-8'))
            print("✅ Servidor está respondendo!")
            print(f"Resposta: {data}")
            sys.exit(0)
        else:
            print(f"❌ Servidor respondeu com status: {response.status}")
            sys.exit(1)
except Exception as e:
    print(f"❌ Erro ao conectar ao servidor: {e}")
    sys.exit(1)
