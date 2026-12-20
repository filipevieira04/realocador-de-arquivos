from functions import movedor, caminho

pasta_inicial = caminho("inicial")
pasta_final = caminho("final")

if pasta_inicial == pasta_final:
    print("A pasta inicial e a final não podem ser a mesma!")
    raise SystemExit

movidos = 0
ignorados = 0

for item in list(pasta_inicial.rglob("*")):
    if not item.is_file():
        continue

    if item.is_relative_to(pasta_final):
        continue

    if movedor(item, pasta_final):
        movidos += 1
    else:
        ignorados += 1

print(f"Concluído: {movidos} movido(s), {ignorados} ignorado(s).")
