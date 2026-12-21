import numpy as np, faiss
vecs = np.array([[1,0,0,0], [0,1,0,0], [0.9,0.1,0,0]], dtype="float32")
index = faiss.IndexFlatL2(4)
index.add(vecs)
q = np.array([[1,0,0,0]], dtype = "float32")
D, I = index.search(q, 2)
print(I, D)