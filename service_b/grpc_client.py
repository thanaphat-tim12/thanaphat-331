import grpc
import user_pb2
import user_pb2_grpc

def get_user_info(user_id: int):
    channel = grpc.insecure_channel("service_a:50051")
    stub = user_pb2_grpc.UserServiceStub(channel)

    try:
        response = stub.GetUser(user_pb2.UserRequest(id=user_id))
        return {
            "id": response.id,
            "name": response.name,
            "email": response.email
        }
    except grpc.RpcError as e:
        return {"error": "User not found"}
