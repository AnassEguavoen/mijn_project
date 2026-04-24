def maak_matrix(rijen, kolommen, waarde=0):
    """Matrix aanmaken"""
    matrix=[[waarde for _ in range(kolommen)] for _ in range(rijen)]
    return matrix

def toon_matrix(matrix):
    "Matrix tonen"
    print(matrix)

def transpose_matrix(matrix):
    """Matrix transposen"""
    transposed = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]
    return transposed

def som_rij(matrix, rij_index):
    """Som van alle elementen in een rij"""
    som = sum(matrix[rij_index])
    return som

def som_kolom(matrix, kolom_index):
    """Som van alle elementen in een kolom"""
    som = 0
    for rij in matrix:
        som += rij[kolom]
    return som
