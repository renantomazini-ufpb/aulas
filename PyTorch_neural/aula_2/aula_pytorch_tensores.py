
# Sintaxe básica do PyTorch

lista = [[1,2,3], [4,5,6]]

# se obedece as dimensionalidades de uma matriz, é possível criar um tensor a partir de uma lista
import torch
tensor = torch.tensor(lista)
print(tensor)
print(tensor.dtype)

# é possivel criar com tipo explicito

tensor_float = torch.tensor(lista, dtype=torch.float32)
print(tensor_float)

# é possível criar um tensor a partir de uma matriz do numpy
import numpy as np
arr = np.random.rand(3,4)
array = np.array(lista)
tensor_from_array = torch.from_numpy(array)

print(tensor_from_array)
print(tensor_from_array.dtype)

# criar tensores vazios, ou com uns, ou com distribuição aleatória
tns_vazio = torch.empty(2,3)
tns_zeros = torch.zeros(2,3)
tns_ones = torch.ones(2,3)
tns_aleatorio = torch.randn(2,3)
print("-----")
print(tns_vazio)
print(tns_zeros)
print(tns_ones)
print(tns_aleatorio)

#converter array para numpy de volta
print("-----")
arr = tns_aleatorio.numpy()
arr2 = tns_ones.data.numpy()
print(arr)
print(arr2)
print(type(arr))

# size() e .view() para mudar a forma do tensor
print("-----")
tns = torch.randn(4,4,3) # 4 blocos, cada bloco tem 4 linhas e 3 colunas
print(tns.size()) # torch.Size([4, 4, 3])
tns_reshape = tns.view(4,12) # 4 blocos, cada bloco tem 12 colunas (4*3)
print(tns_reshape.size()) # torch.Size([4, 12])
tns_reshape2 = tns.view(16,3) # 16 blocos, cada bloco tem 3 colunas (4*4)
print(tns_reshape2.size()) # torch.Size([16, 3])

# manter a primeira dimensão e mudar as outras
tns_reshape3 = tns.view(4, -1) # 4 blocos, cada bloco tem 12 colunas (4*3)
print(tns_reshape3.size()) # torch.Size([4, 12])
