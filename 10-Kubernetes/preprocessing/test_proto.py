
import numpy as np
from proto import np_to_protobuf

# Create sample float32 data
data = np.array([[1.0, 2.0, 3.0]], dtype="float32")

# Convert NumPy array to TensorFlow protobuf
proto = np_to_protobuf(data)

print("Data type:", proto.dtype)
print("Shape:", [dim.size for dim in proto.tensor_shape.dim])
print("Tensor content bytes:", len(proto.tensor_content))
print("Expected bytes:", data.nbytes)
