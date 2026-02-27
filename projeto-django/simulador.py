import requests
import time 
import random 

# O endereço do seu Django 

URL = "http://localhost:8000/metrics"

print(" Simulador iniciado... Gerando tráfego no Django")

while True:
	
	try:
		#Escolhe um tempo de espera aleatorio para não ser mecanico 
		espera = random.uniform(0.1,1024.0)
		time.sleep(espera)

		# Faz a requisição 
		response = requests.get(URL)

		if response.status_code == 200:
			print(f"Sucesso! Status: {response.status_code} | Espera: {espera:.2f}s")
		else:
			print(f"Erro no servidor: {response.status_code}")
	
	except Expection as e:
		print(f"Falha ao conectar no Django: {e}")
		time.sleep(5)

