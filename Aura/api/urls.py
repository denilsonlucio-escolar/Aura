from django.urls import path
from . import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Produtos
    path('produtos/', views.ProdutoListCreateAPIView.as_view(), name='api_produtos'),
    path('produtos/<int:pk>/', views.ProdutoDetailAPIView.as_view(), name='api_produto_detalhe'),

    # Categorias
    path('categorias/', views.CategoriaListCreateAPIView.as_view(), name='api_categorias'),
    path('categorias/<int:pk>/', views.CategoriaDetailAPIView.as_view(), name='api_categoria_detalhe'),

    #Usuario
    path('usuarios/cadastro/', views.UsuarioCadastroAPIView.as_view(), name='api_usuario_cadastro'),
    path('usuarios/meus-dados/', views.MeusDadosAPIView.as_view(), name='api_meus_dados'),
    path('usuarios/meus-dados/editar/', views.MeusDadosEditarAPIView.as_view(), name='api_meus_dados_editar'),

    #Pedido
    path('pedidos/', views.PedidoListAPIView.as_view(), name='api_pedidos'),
    path('pedidos/<int:pk>/', views.PedidoDetailAPIView.as_view(), name='api_pedido_detalhe'),
    path('pedidos/criar/',views.PedidoCreateAPIView.as_view(), name='api_pedido_criar'),


    # Autenticação JWT
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Endereços
path('enderecos/',views.EnderecoListCreateAPIView.as_view(), name='api_enderecos'),
path('enderecos/<int:pk>/',views.EnderecoDetailAPIView.as_view(), name='api_endereco_detalhe'),


    
]