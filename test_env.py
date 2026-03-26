import torch
import torch_geometric

print("torch version: ", torch.__version__)
print("torch_geometric version: ", torch_geometric.__version__)
print("cuda available :", torch.cuda.is_available())
print("Pyg loaded Ok")
