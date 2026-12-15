from datetime import datetime
import os as o

o.system("cls")

agora = datetime.now()

print(f"Data e hora atual: {agora.strftime('%d/%m/%Y  %H:%M:%S')}")

print(f"{agora.day}/{agora.month}/{agora.year}")
print(f"{agora.hour}:{agora.minute}:{agora.second}")