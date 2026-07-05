from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class CalcularView(APIView):
    def post(self, request):
        # Captura os dados enviados no corpo do JSON
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')
        operacao = request.data.get('operacao')  # somar, subtrair, multiplicar, dividir

        # Validação básica para garantir que os dados existem e são números
        if num1 is None or num2 is None or not operacao:
            return Response(
                {"erro": "Por favor, envie 'num1', 'num2' e 'operacao'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response(
                {"erro": "Os valores de 'num1' e 'num2' devem ser numéricos."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Execução das operações aritméticas
        if operacao == 'somar':
            resultado = num1 + num2
        elif operacao == 'subtrair':
            resultado = num1 - num2
        elif operacao == 'multiplicar':
            resultado = num1 * num2
        elif operacao == 'dividir':
            if num2 == 0:
                return Response(
                    {"erro": "Divisão por zero não é permitida."},
                    status=status.HTTP_400_BAD_REQUEST
                )
            resultado = num1 / num2
        else:
            return Response(
                {"erro": "Operação inválida. Use: somar, subtrair, multiplicar ou dividir."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Retorna o resultado final
        return Response({"resultado": resultado}, status=status.HTTP_200_OK)