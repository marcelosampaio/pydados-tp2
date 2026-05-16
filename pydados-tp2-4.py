def main():
    cpfs_importados = [
    "12345678900", "98765432100", "11122233344", "55566677788",
    "12345678900", "98765432100", "22233344455", "33344455566",
    "44455566677", "55566677788", "66677788899", "77788899900",
    "88899900011", "99900011122", "11122233344", "12312312312",
    "23423423423", "34534534534", "45645645645", "56756756756",
    "67867867867", "78978978978", "89089089089", "90190190190",
    "98765432100", "55566677788", "44455566677", "44455566677"
]
    # total original (cpfs importados)
    print("CPFs importados (total original):", len(cpfs_importados))

    # quantidade de cpfs únicos
    cpfs_unicos = set(cpfs_importados)

    # total de cpfs únicos
    print("CPFs únicos (total único):", len(cpfs_unicos))
    
    # total de cpfs repetidos
    cpfs_repetidos_total = len(cpfs_importados) - len(cpfs_unicos)
    print("CPFs repetidos (total repetido):", cpfs_repetidos_total)

    # lista dos cpfs repetidos
    cpfs_repetidos = set()
    for cpf in cpfs_importados:
        if cpfs_importados.count(cpf) > 1:
            cpfs_repetidos.add(cpf)
    print("CPFs repetidos mais de uma vez:", sorted(cpfs_repetidos))

# corpo principal
if __name__ == "__main__":
    main()