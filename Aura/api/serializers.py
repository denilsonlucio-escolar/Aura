
from rest_framework import serializers
from produtos.models import Produto, Categoria
from django.contrib.auth.models import User
from pedidos.models import Pedido, ItemPedido
from django.db import transaction
from usuarios.models import Cliente
from usuarios.models import Endereco


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ProdutoSerializer(serializers.ModelSerializer):
    categoria_nome = serializers.CharField(
        source='categoria.nome',
        read_only=True
    )

    class Meta:
        model = Produto
        fields = '__all__'



class UsuarioCadastroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def validate_email(self, value):
        if Cliente.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Este e-mail já está cadastrado."
            )
        return value

    @transaction.atomic
    def create(self, validated_data):
        usuario = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        Cliente.objects.create(
            usuario=usuario,
            nome=usuario.username,
            sobrenome='',
            email=usuario.email,
            senha='',
            telefone='',
            sexo='',
            cpf=''
        )

        return usuario



class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class ItemPedidoSerializer(serializers.ModelSerializer):
    produto_nome = serializers.CharField(
        source='produto.nome',
        read_only=True
    )
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = ItemPedido
        fields = [
            'id',
            'produto',
            'produto_nome',
            'quantidade',
            'preco_unitario',
            'subtotal'
        ]

    def get_subtotal(self, obj):
        return obj.subtotal()


class PedidoSerializer(serializers.ModelSerializer):
    itens = ItemPedidoSerializer(many=True, read_only=True)
    cliente_nome = serializers.CharField(
        source='cliente.nome',
        read_only=True
    )

    class Meta:
        model = Pedido
        fields = [
            'id',
            'cliente',
            'cliente_nome',
            'data_pedido',
            'status',
            'itens'
        ]
        read_only_fields = ['cliente', 'data_pedido']


class ItemPedidoCreateSerializer(serializers.Serializer):
    produto = serializers.PrimaryKeyRelatedField(
        queryset=Produto.objects.all()
    )
    quantidade = serializers.IntegerField(min_value=1)


class PedidoCreateSerializer(serializers.Serializer):
    itens = ItemPedidoCreateSerializer(many=True)

    def validate_itens(self, itens):
        if not itens:
            raise serializers.ValidationError(
                "O pedido precisa ter pelo menos um item."
            )
        return itens

    @transaction.atomic
    def create(self, validated_data):
        usuario = self.context['request'].user

        try:
            cliente = Cliente.objects.get(usuario=usuario)
        except Cliente.DoesNotExist:
            raise serializers.ValidationError(
                "Este usuário não possui um cadastro de cliente."
            )

        pedido = Pedido.objects.create(
            cliente=cliente,
            status='Pendente'
        )

        for item in validated_data['itens']:
            produto = Produto.objects.select_for_update().get(
                pk=item['produto'].pk
            )
            quantidade = item['quantidade']

            if produto.estoque < quantidade:
                raise serializers.ValidationError(
                    f"Estoque insuficiente para {produto.nome}."
                )

            ItemPedido.objects.create(
                pedido=pedido,
                produto=produto,
                quantidade=quantidade,
                preco_unitario=produto.preco
            )

            produto.estoque -= quantidade
            produto.save(update_fields=['estoque'])

        return pedido

class EnderecoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Endereco
        fields = [
            'id',
            'rua',
            'numero',
            'complemento',
            'bairro',
            'cidade',
            'estado',
            'cep'
        ]
        read_only_fields = ['id']


class ClienteDadosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = [
            'id',
            'nome',
            'sobrenome',
            'email',
            'telefone',
            'sexo',
            'data_nascimento',
            'cpf'
        ]
        read_only_fields = ['id']

    def validate_email(self, value):
        cliente = self.instance

        if Cliente.objects.filter(email=value).exclude(pk=cliente.pk).exists():
            raise serializers.ValidationError(
                "Este e-mail já está cadastrado."
            )

        if User.objects.filter(email=value).exclude(
            pk=cliente.usuario.pk
        ).exists():
            raise serializers.ValidationError(
                "Este e-mail já está sendo utilizado."
            )

        return value

    @transaction.atomic
    def update(self, instance, validated_data):
        usuario = instance.usuario

        instance.nome = validated_data.get('nome', instance.nome)
        instance.sobrenome = validated_data.get(
            'sobrenome', instance.sobrenome
        )
        instance.email = validated_data.get('email', instance.email)
        instance.telefone = validated_data.get(
            'telefone', instance.telefone
        )
        instance.sexo = validated_data.get('sexo', instance.sexo)
        instance.data_nascimento = validated_data.get(
            'data_nascimento', instance.data_nascimento
        )
        instance.cpf = validated_data.get('cpf', instance.cpf)

        instance.save()

        usuario.first_name = instance.nome
        usuario.last_name = instance.sobrenome
        usuario.email = instance.email
        usuario.save(update_fields=[
            'first_name',
            'last_name',
            'email'
        ])

        return instance

