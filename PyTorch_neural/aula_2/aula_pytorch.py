
# Sintaxe básica do PyTorch

lista = [[1,2,3], [4,5,6]]

# se obedece as dimensionalidades de uma matriz, é possível criar um tensor a partir de uma lista
import torch
tensor = torch.tensor(lista)
print(tensor)
print(tensor.dtype)