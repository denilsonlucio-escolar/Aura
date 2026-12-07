from rest_framework import generics
from rest_framework.permissions import (
    IsAuthenticated,
    AllowAny,
    BasePermission,
    SAFE_METHODS
)
from rest_framework.response import Response

from produtos.models import Produto, Categoria
from pedidos.models import Pedido
from usuarios.models import Endereco

from .serializers import (
    ProdutoSerializer,
    CategoriaSerializer,
    UsuarioCadastroSerializer,
    UsuarioSerializer,
    PedidoSerializer,
    PedidoCreateSerializer,
    EnderecoSerializer,
    ClienteDadosSerializer,
)

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


class ProdutoListCreateAPIView(generics.ListCreateAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [IsAdminOrReadOnly]


class ProdutoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [IsAdminOrReadOnly]


class CategoriaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminOrReadOnly]


class CategoriaDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminOrReadOnly]

class UsuarioCadastroAPIView(generics.CreateAPIView):
    serializer_class = UsuarioCadastroSerializer
    permission_classes = [AllowAny]

class MeusDadosAPIView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

class PedidoListAPIView(generics.ListAPIView):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pedido.objects.filter(
            cliente__usuario=self.request.user
        )


class PedidoDetailAPIView(generics.RetrieveAPIView):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pedido.objects.filter(
            cliente__usuario=self.request.user
        )

class PedidoCreateAPIView(generics.CreateAPIView):
    serializer_class = PedidoCreateSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        pedido = serializer.save()

        resposta = PedidoSerializer(pedido)
        return Response(resposta.data, status=201)

class EnderecoListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = EnderecoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Endereco.objects.filter(
            cliente__usuario=self.request.user
        )

    def perform_create(self, serializer):
        cliente = self.request.user.cliente
        serializer.save(cliente=cliente)


class EnderecoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EnderecoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Endereco.objects.filter(
            cliente__usuario=self.request.user
        )

class MeusDadosEditarAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = ClienteDadosSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user.cliente